[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# .azure
**In one sentence:** The `.azure` component defines the Azure DevOps 1ES build pipeline that builds, signs, and publishes the .NET `AutoGen.sln` NuGet packages on a daily schedule.
## Key points
- `.azure/pipelines/build.yaml` schedules a daily midnight build on `main` with `always: true`, including CodeQL on scheduled runs (`.azure/pipelines/build.yaml:9-15`).
- The entry pipeline delegates all work to the `build_test` stage via template `/.azure/pipelines/templates/build.yaml@self` (`.azure/pipelines/build.yaml:81-84`).
- It selects the 1ES pipeline template by project: `1ES.Unofficial.PipelineTemplate.yml` for `GitHub - PR Builds`, otherwise `1ES.Official.PipelineTemplate.yml` (`.azure/pipelines/build.yaml:69-72`).
- The build job builds `AutoGen.sln` with `DotNetCoreCLI@2` (`command: build`) and packs it with `dotnet pack --no-build --no-restore` (`.azure/pipelines/templates/build.yaml:211-215`, `.azure/pipelines/templates/build.yaml:301-305`).
- Publishing is conditional: pipeline artifacts, nightly feed `AGPublic/AutoGen-Nightly`, and external nuget.org publish are gated on `publish_artifacts`, `publish_nightly`, and `codesign + publish_nuget` respectively (`.azure/pipelines/templates/build.yaml:156-178`).
- ESRP code signing of `AutoGen*.dll` / `Microsoft.AutoGen.*.dll` and of `*.nupkg` is gated on `esrp_signing` (derived from `codesign`) using key codes `CP-230012` (Signtool) and `CP-401405` (NuGetSign) (`.azure/pipelines/templates/build.yaml:226-300`, `.azure/pipelines/templates/build.yaml:311-347`).
- `vars.yaml` fixes shared variables (`build_flags`, `solution`, `codesign_runtime`) and makes official builds CodeQL-enabled with `Codeql.SourceRoot: src` and TSA only on scheduled builds (`.azure/pipelines/templates/vars.yaml:355-384`).
---
## Entry pipeline — `.azure/pipelines/build.yaml`
Parameters (exact names, types, defaults):

| Name | Type | Default |
|---|---|---|
| `build_configuration` | string (`Release`, `Debug`) | `Release` |
| `include_suffix` | boolean | `true` |
| `version_suffix` | string | `dev.$(Build.BuildNumber)` |
| `codesign` | boolean | `false` |
| `skip_test` | boolean | `false` |
| `publish_nuget` | boolean | `false` |
| `publish_nightly` | boolean | `true` |
| `publish_artifacts` | boolean | `false` |
| `runCodeQL3000` | boolean | `false` |

Verbatim excerpts:
```yaml
schedules:
- cron: "0 0 * * *"
  displayName: 'Daily midnight build (including CodeQL)'
  branches:
    include:
    - main
  always: true
```
```yaml
variables:
- template: templates/vars.yaml
```
```yaml
resources:
  repositories:
  - repository: 1ESPipelineTemplates
    type: git
    name: 1ESPipelineTemplates/1ESPipelineTemplates
    ref: refs/tags/release
```
```yaml
extends:
  ${{ if eq(variables['System.TeamProject'], 'GitHub - PR Builds') }}:
    template: v1/1ES.Unofficial.PipelineTemplate.yml@1ESPipelineTemplates
  ${{ else }}:
    template: v1/1ES.Official.PipelineTemplate.yml@1ESPipelineTemplates
  parameters:
    settings:
      skipBuildTagsForGitHubPullRequests: true
    pool:
      name: $(pool_name)
      image: $(pool_image)
      os: windows
    stages:
    - stage: build_test
      displayName: Build and Tests
      jobs:
      - template: /.azure/pipelines/templates/build.yaml@self
```

All nine parameters are forwarded verbatim to the template (`build_configuration`, `include_suffix`, `version_suffix`, `codesign`, `skip_test`, `publish_nightly`, `publish_nuget`, `runCodeQL3000`, `publish_artifacts`) (`.azure/pipelines/build.yaml:86-94`).

## Build job — `.azure/pipelines/templates/build.yaml`
Parameters differ from the entry pipeline in two defaults: `version_suffix` defaults to `ci.$(Build.BuildNumber)` instead of `dev.$(Build.BuildNumber)`, and `publish_nightly` defaults to `false` instead of `true` (`.azure/pipelines/templates/build.yaml:112-127`).

Job header and outputs:
```yaml
- job: Build
  displayName: Build and create NuGet packages
  variables:
    publishVstsFeed: 'AGPublic/AutoGen-Nightly'
    ${{ if eq(parameters.codesign, true) }}:
      esrp_signing: true
    ${{ else }}:
      esrp_signing: false
```
```yaml
      - ${{ if eq(parameters.publish_artifacts, true) }}:
        - output: pipelineArtifact
          targetPath: '$(build.sourcesdirectory)/dotnet/artifacts'
          artifactName: artifacts folder
      - ${{ if eq(parameters.publish_nightly, true) }}:
        - output: nuget
          packageParentPath: $(Pipeline.Workspace)
          packagesToPush: $(build.sourcesdirectory)/dotnet/artifacts/**/*.nupkg;$(build.sourcesdirectory)/dotnet/artifacts/**/*.snupkg
          nuGetFeedType: internal
          publishVstsFeed: $(publishVstsFeed)
          allowPackageConflicts: true
      - ${{ if and(eq(parameters.codesign, true), eq(parameters.publish_nuget, true)) }}:
        - output: nuget
          nuGetFeedType: external
          publishFeedCredentials: dotnet-orleans-nuget
          packagesToPush: $(build.sourcesdirectory)/dotnet/artifacts/**/*.nupkg;$(build.sourcesdirectory)/dotnet/artifacts/**/*.snupkg
          publishPackageMetadata: true
          allowPackageConflicts: true
```

Build steps in order:
1. `checkout: self` with `lfs: true` (`.azure/pipelines/templates/build.yaml:180-181`).
2. `UseDotNet@2` with `useGlobalJson: true`, `workingDirectory: $(Build.SourcesDirectory)/dotnet` (`.azure/pipelines/templates/build.yaml:182-186`).
3. `PowerShell@2` installs `uv` via `irm https://astral.sh/uv/install.ps1 | iex` (`.azure/pipelines/templates/build.yaml:187-194`).
4. `Bash@3` clears NuGet locals and runs `dotnet workload install aspire` (`.azure/pipelines/templates/build.yaml:195-201`).
5. Conditional `CodeQL3000Init@0` plus `##vso[build.addbuildtag]CodeQL3000` when `variables.runCodeQL3000 == 'true'` (`.azure/pipelines/templates/build.yaml:202-209`).
6. `DotNetCoreCLI@2` build (`.azure/pipelines/templates/build.yaml:210-220`):
```yaml
  - task: DotNetCoreCLI@2
    displayName: Build
    inputs:
      command: build
      arguments: '$(build_flags) /bl:${{parameters.build_configuration}}-Build.binlog /p:Configuration=${{parameters.build_configuration}} /p:ContinuousIntegrationBuild=true $(solution)'
      workingDirectory: $(Build.SourcesDirectory)/dotnet
    env:
      ${{ if and(eq(parameters.include_suffix, true), eq(parameters.publish_nuget, false)) }}:
        VersionSuffix: ${{parameters.version_suffix}}
      OfficialBuild: $(official_build)
```
7. Conditional `CodeQL3000Finalize@0` (`.azure/pipelines/templates/build.yaml:222-224`).
8. Conditional DLL signing block (`esrp_signing == true`): copies `**/bin/**/AutoGen*.dll` and `**/bin/**/Microsoft.AutoGen.*.dll` to `$(build.artifactstagingdirectory)\codesign`, signs with `SFP.build-tasks.custom-build-task-1.EsrpCodeSigning@5` (`ConnectedServiceName: 'AI Frontiers ESRP'`, `AuthAKVName: 'aif-autogen-esrp-kv'`, `AuthCertName: 'AIF-PME-InfrastructureAuth'`, `AuthSignCertName: 'AutoGenPublishESRPPKI'`), then copies signed files back (`.azure/pipelines/templates/build.yaml:226-300`).
9. `CmdLine@2` pack (`.azure/pipelines/templates/build.yaml:301-309`):
```yaml
  - task: CmdLine@2
    displayName: Pack
    inputs:
      script: 'dotnet pack --no-build --no-restore $(build_flags) /bl:${{parameters.build_configuration}}-Pack.binlog /p:Configuration=${{parameters.build_configuration}} /p:ContinuousIntegrationBuild=true $(solution)'
      workingDirectory: $(Build.SourcesDirectory)/dotnet
```
10. Conditional NuGet signing block (`esrp_signing == true`): signs `*.nupkg` under `$(build.sourcesdirectory)/dotnet/artifacts/package/${{parameters.build_configuration}}` with `CP-401405` / `NuGetSign` + `NuGetVerify` (`.azure/pipelines/templates/build.yaml:311-347`).

Note: no file in this chunk consumes the `skip_test` parameter in any step; it is declared and forwarded but has no referenced use in the shown templates (`.azure/pipelines/build.yaml:37-40`, `.azure/pipelines/templates/build.yaml:120-123`).

## Shared variables — `.azure/pipelines/templates/vars.yaml`
Verbatim:
```yaml
variables:
  build_flags: ' /m /v:m'
  solution: 'AutoGen.sln'
  codesign_runtime: '2.1.x'
  GDN_SUPPRESS_FORKED_BUILD_WARNING: true
  MicroBuildOutputFolderOverride: '$(Agent.TempDirectory)'
  Codeql.SkipTaskAutoInjection: true
```
Pool selection sets `pool_name: '1es-agpublish-pool'` and `pool_image: 'agpublish-agent-image'` on all branches shown; `official_build` is `false` only for `GitHub - PR Builds`, `true` otherwise (`.azure/pipelines/templates/vars.yaml:363-374`).

CodeQL variables for official (non-PR) builds (`.azure/pipelines/templates/vars.yaml:375-386`):

| Variable | Value |
|---|---|
| `Codeql.Cadence` | `0` |
| `Codeql.Enabled` | `true` |
| `Codeql.SourceRoot` | `src` |
| `Codeql.TSAEnabled` | `${{ eq(variables['Build.Reason'], 'Schedule') }}` |
| `Codeql.TSAOptionsPath` | `'$(Build.SourcesDirectory)/.config/tsaoptions.json'` |
| `runCodeQL3000` | `${{ or(eq(variables['Build.Reason'], 'Schedule'), and(eq(variables['Build.Reason'], 'Manual'), eq(parameters.runCodeQL3000, 'true'))) }}` |

**Covers:** `.azure/pipelines/build.yaml`, `.azure/pipelines/templates/build.yaml`, `.azure/pipelines/templates/vars.yaml`
