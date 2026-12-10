> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Tests
**In one sentence:** The `tests/` component provides Playwright end-to-end coverage for signup/onboarding and job registration plus Prisma-backed global setup/teardown helpers that seed and clean the test database.
## Key points
- E2E spec at `tests/e2e/e2e.spec.ts:11` automates account creation via `/login`, `Continue with Email`, magic-link flow, and org/project onboarding (`tests/e2e/e2e.spec.ts:11-29`).
- Second E2E test at `tests/e2e/e2e.spec.ts:31` verifies jobs from the test Next.js project by navigating Projects, `Test Project`, `Environments & API Keys`, and `Jobs` (`tests/e2e/e2e.spec.ts:31-51`).
- Global setup at `tests/global.setup.ts:59` seeds a fixed `test-user@test.com` user, `test-org` organization, and `test-project` project via Prisma (`tests/global.setup.ts:60-107`).
- Setup creates fixed `dev` and `prod` runtime environments with fixed API keys `tr_dev_test-api-key` and `tr_prod_test-api-key` (`tests/global.setup.ts:110-154`).
- Global teardown at `tests/global.teardown.ts:166` deletes the `test-org` organization and `test-user@test.com` user (`tests/global.teardown.ts:168-176`).
- Shared `setDB(cb)` helper in `tests/utils.ts:190` constructs a `PrismaClient` from `process.env.DATABASE_URL`, connects, runs the callback, then disconnects (`tests/utils.ts:190-205`).
- The component consists of exactly 4 source files: `tests/e2e/e2e.spec.ts` (44 lines), `tests/global.setup.ts` (103 lines), `tests/global.teardown.ts` (18 lines), `tests/utils.ts` (21 lines).
---
## E2E spec (`tests/e2e/e2e.spec.ts`)
Playwright `test, expect` flow for onboarding (`tests/e2e/e2e.spec.ts:9`):

```ts
test("Create an account", async ({ page }) => {
  await page.goto("/login");
  await page.getByRole("link", { name: "Continue with Email" }).click();

  await page.getByPlaceholder("Email Address").type(`test_${Math.random()}@test.com`);
  await page.getByRole("button", { name: "Send a magic link" }).click();

  await expect(page.getByText("Welcome to Trigger.dev")).toBeVisible();
  await page.getByLabel("Full name").type("John Doe");
  await page.getByRole("button", { name: "Continue" }).click();

  await page.getByLabel("Organization name").type("Test Org");
  await page.getByLabel("Project name").type("Test Project");
  await page.getByRole("button", { name: "Create" }).click();

  await expect(
    page.locator("h1").filter({ hasText: /^Choose a framework to get started/ })
  ).toBeVisible();
});
```

Job-verification flow uses the seeded `test-user@test.com` account (`tests/e2e/e2e.spec.ts:31-51`):

```ts
test("Verify jobs from the test nextjs project", async ({ page }) => {
  await page.goto("/");
  await page.getByRole("link", { name: "Continue with Email" }).click();

  await page.getByPlaceholder("Email Address").type("test-user@test.com");
  await page.getByRole("button", { name: "Send a magic link" }).click();

  await page.getByRole("link", { name: "Projects" }).click();
  await page.locator("a").filter({ hasText: "Test Project" }).click();

  await page.getByRole("link", { name: "Environments & API Keys" }).click();
  await expect(page.locator("h2").filter({ hasText: "Environments & API Keys" })).toBeVisible();
  await expect(
    page.locator("h3").filter({ hasText: "nextjs-test" })
    // Set the timeout high to allow the cli to register jobs
  ).toBeVisible({ timeout: 15000 });

  await page.getByRole("link", { name: "Jobs" }).click();
  await expect(page.locator("h2").filter({ hasText: /^Jobs$/ })).toBeVisible();
  await expect(page.getByRole("link", { name: /Test Job One/ })).toBeVisible();
});
```

| Selector / parameter | Value |
|---|---|
| `page.goto` targets | `"/login"`, `"/"` (`tests/e2e/e2e.spec.ts:12,32`) |
| Login link | `{ name: "Continue with Email" }` (`tests/e2e/e2e.spec.ts:13,33`) |
| Email placeholder | `"Email Address"` (`tests/e2e/e2e.spec.ts:15,35`) |
| Magic-link button | `{ name: "Send a magic link" }` (`tests/e2e/e2e.spec.ts:16,36`) |
| Job wait timeout | `{ timeout: 15000 }` for `nextjs-test` registration (`tests/e2e/e2e.spec.ts:46`) |
| Expected job link | `/Test Job One/` (`tests/e2e/e2e.spec.ts:50`) |

## Global setup (`tests/global.setup.ts`)
`setup` seeds the database via `setDB` (`tests/global.setup.ts:59-60`):

```ts
const setup = async () => {
  await setDB(async (prisma) => {
```

Seeded records and exact parameters:

| Record | Exact parameters |
|---|---|
| User (`tests/global.setup.ts:62-69`) | `email: "test-user@test.com"`, `name: "Test User"`, `authenticationMethod: "MAGIC_LINK"`, `confirmedBasicDetails: true` |
| Organization (`tests/global.setup.ts:73-86`) | `title: "Test Organization"`, `slug: "test-org"`, member `{ userId: user.id, role: "ADMIN" }` |
| Project (`tests/global.setup.ts:89-107`) | `name: "Test Project"`, `slug: "test-project"`, `externalRef: "test-project-123"`, `organization.connect.slug: organization.slug` |
| Dev environment (`tests/global.setup.ts:110-131`) | `slug: "dev"`, `apiKey: "tr_dev_test-api-key"`, `pkApiKey: "tr_dev_pk_test-api-key"`, `autoEnableInternalSources: false`, `type: "DEVELOPMENT"`, `shortcode: "octopus-tentacles"` |
| Prod environment (`tests/global.setup.ts:133-154`) | `slug: "prod"`, `apiKey: "tr_prod_test-api-key"`, `pkApiKey: "tr_prod_pk_test-api-key"`, `autoEnableInternalSources: false`, `type: "PRODUCTION"`, `shortcode: "stripey-zebra"` |

Both environments connect `organization.id`, `project.id`, and `orgMember: { connect: { id: project.organization.members[0].id } }` (`tests/global.setup.ts:117-127,140-150`).

## Global teardown (`tests/global.teardown.ts`)
`teardown` removes the seeded fixtures (`tests/global.teardown.ts:166-167`):

```ts
const teardown = async () => {
  await setDB(async (prisma) => {
    // Delete test organization
    await prisma.organization.delete({
      where: { slug: "test-org" },
    });

    // Delete test user
    await prisma.user.delete({
      where: { email: "test-user@test.com" },
    });
  });
};

export default teardown;
```

## DB helper (`tests/utils.ts`)
`SetDBCallback` and `setDB` use `DATABASE_URL` with explicit `directUrl` omission (`tests/utils.ts:186-205`):

```ts
import { PrismaClient } from "@trigger.dev/database";

type SetDBCallback = (prisma: PrismaClient) => Promise<void>;

export const setDB = async (cb: SetDBCallback) => {
  const { DATABASE_URL } = process.env;

  const prisma = new PrismaClient({
    datasources: {
      db: {
        url: DATABASE_URL,
        // We can't set directUrl here, and we don't have to
      },
    },
  });

  await prisma.$connect();
  await cb(prisma);
  await prisma.$disconnect();
};
```

| Parameter | Meaning |
|---|---|
| `cb: SetDBCallback` (`tests/utils.ts:190`) | `(prisma: PrismaClient) => Promise<void>` callback run between connect/disconnect (`tests/utils.ts:188,202-204`) |
| `DATABASE_URL` (`tests/utils.ts:191`) | `process.env` database URL passed as `datasources.db.url` (`tests/utils.ts:196`) |

**Covers:** `tests/e2e/e2e.spec.ts`, `tests/global.setup.ts`, `tests/global.teardown.ts`, `tests/utils.ts`
