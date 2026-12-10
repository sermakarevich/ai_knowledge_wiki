[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Util
**In one sentence:** `util/` is the shared Rust helper layer providing typed byte counts, durations, compact/interned/validated strings, and dependency-free pseudo-random utilities used across Restate crates.
## Key points
- `util/bytecount` defines `ByteCount<const CAN_BE_ZERO: bool = true>(u64)` with alias `NonZeroByteCount = ByteCount<false>`, plus `ZERO`, `new`, `saturating_add`/`saturating_mul`, `Add`/`Mul`, cross-zero/non-zero `PartialEq`/`PartialOrd`, `Display` via `ByteSize`, and `FromStr`/`From` conversions (`util/bytecount/src/lib.rs:212`).
- `ByteCount` serializes as a human-readable string when `serializer.is_human_readable()` and as a raw `u64` otherwise, deserializing via `ByteCountVisitor` with `visit_i64`/`visit_u64`/`visit_str` and zero-rejection when `CAN_BE_ZERO` is false, plus `SerializeAs`/`DeserializeAs` impls for `u64`, `usize`, `NonZeroUsize`, and `NonZeroU64` (`util/bytecount/src/serde.rs:499`).
- `ByteCount` has JSON-schema names `HumanBytes` and `NonZeroHumanBytes` with pattern `^\d+(\.\d+)? ?[KMG]B$`, and bilrost proxied encodings with `type Proxy = u64` via `encode_proxy`/`decode_proxy` delegated to `Varint` and `Fixed` for both `ByteCount<true>` and `ByteCount<false>` (`util/bytecount/src/schema.rs:431`).
- `util/random` is a dependency-free thread-local xorshift* generator seeded from a process-wide `AtomicUsize` counter hashed with `DefaultHasher`, exposing `pseudo_random() -> u64` and `psuedo_shuffle<T>(slice: &mut [T])` (Fisher–Yates via `gen_index`), explicitly not cryptographically secure and not reproducible across threads (`util/random/src/lib.rs:817`).
- `util/string` centers on 24-byte `ReString(Inner)` with `Inner::Inlined(CompactString)` vs `Inner::RefCounted(Arc<str>)`, `INLINE_CAPACITY = size_of::<String>()`, zero-copy `from_static`, `dispatch_str`/`dispatch_compact` promotion rules, and `from_utf8_buf`/`from_utf8_buf_unchecked` paths; `Option<ReString>` is the same size via niche optimization (`util/string/src/string.rs:1938`).
- `Interned<S>` deduplicates long-lived strings in a per-`S` thread-local `RefCell<HashSet<ReString>>` pool via the `Internable` trait, bypassing the pool for short strings (`s.len() <= INLINE_CAPACITY`) and already-owned `Arc<str>`/`ReString`/`'static str` inputs, with `ThreadInterner::try_get_or_intern`/`get_or_intern_unchecked` as the only insert paths (`util/string/src/interned.rs:1008`).
- `RestrictedValue` validates non-empty, `MAX_LEN = 36` bytes, charset `[a-zA-Z0-9_.-]` via a 256-entry const byte table, with `RestrictedValueError::{Empty, Invalid, Utf8Error, TooLong}` and `RestateString`/`FromStr`/`new` constructors; `Duration<const CAN_BE_ZERO>` with `FriendlyDuration`/`NonZeroFriendlyDuration` plus `DurationExt::{friendly, friendly_non_zero, add_jitter(factor: f32), jitter(factor: f32)}` and display styles `Days`/`Seconds`/`Hms`/`Iso8601` complete the layer (`util/string/src/restricted_value.rs:1579`).
---
## Bytecount (`util/bytecount/`)
Core type (`util/bytecount/src/lib.rs:212`):

```rust
#[derive(Debug, Clone, Eq, PartialEq, Ord, PartialOrd, Copy, Hash)]
pub struct ByteCount<const CAN_BE_ZERO: bool = true>(u64);
pub type NonZeroByteCount = ByteCount<false>;
```

Constructors and arithmetic (`util/bytecount/src/lib.rs:215`):

```rust
impl ByteCount<true> {
    pub const ZERO: Self = Self(0);
    pub const fn new(value: u64) -> Self {
        Self(value)
    }
    pub const fn saturating_add(self, other: Self) -> ByteCount<true> {
        ByteCount(self.0.saturating_add(other.0))
    }
    pub const fn saturating_mul(self, other: u64) -> ByteCount<true> {
        ByteCount(self.0.saturating_mul(other))
    }
}
```

Non-zero variant (`util/bytecount/src/lib.rs:236`):

```rust
impl ByteCount<false> {
    pub const fn new(value: NonZeroUsize) -> Self {
        Self(value.get() as u64)
    }
    pub const fn as_non_zero_usize(&self) -> NonZeroUsize {
        NonZeroUsize::new(self.0 as usize).expect("ByteCount is not zero")
    }
    pub fn div_ceil(self, rhs: u64) -> ByteCount<false> {
        ByteCount(self.0.div_ceil(rhs))
    }
}
```

Display and accessors (`util/bytecount/src/lib.rs:271`):

```rust
impl<const CAN_BE_ZERO: bool> Display for ByteCount<CAN_BE_ZERO> {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        ByteSize(self.0).fmt(f)
    }
}
```

Parsing (`util/bytecount/src/lib.rs:346`):

```rust
impl FromStr for ByteCount<false> {
    type Err = String;
    fn from_str(s: &str) -> Result<Self, Self::Err> {
        let s: ByteSize = s.parse()?;
        Ok(Self::new(
            NonZeroUsize::new(s.0 as usize).ok_or_else(|| "ByteCount cannot be zero".to_owned())?,
        ))
    }
}
```

Serde: human-readable string vs raw `u64` (`util/bytecount/src/serde.rs:499`):

```rust
impl<const CAN_BE_ZERO: bool> Serialize for ByteCount<CAN_BE_ZERO> {
    fn serialize<S>(&self, serializer: S) -> Result<S::Ok, S::Error>
    where S: Serializer,
    {
        if serializer.is_human_readable() {
            serializer.serialize_str(&ByteSize(self.0).to_restring())
        } else {
            // raw u64 num of bytes
            self.0.serialize(serializer)
        }
    }
}
```

Visitor zero-check (`util/bytecount/src/serde.rs:557`):

```rust
fn visit_u64<E: de::Error>(self, value: u64) -> Result<Self::Value, E> {
    if value <= 0 && !CAN_BE_ZERO {
        return Err(E::invalid_value(
            de::Unexpected::Unsigned(value),
            &"non-zero value",
        ));
    }
    Ok(ByteCount(value))
}
```

Schema (`util/bytecount/src/schema.rs:431`):

```rust
impl schemars::JsonSchema for ByteCount<true> {
    fn schema_name() -> std::borrow::Cow<'static, str> {
        "HumanBytes".into()
    }
    fn json_schema(_generator: &mut schemars::SchemaGenerator) -> schemars::Schema {
        schemars::json_schema!({
            "type": "string",
            "pattern": r"^\d+(\.\d+)? ?[KMG]B$",
            "minLength": 1,
            "title": "Human-readable bytes",
            "description": "Human-readable bytes",
        })
    }
}
```

Bilrost proxy (`util/bytecount/src/bilrost_encoding.rs:64`):

```rust
impl Proxiable for ByteCount<true> {
    type Proxy = u64;
    fn encode_proxy(&self) -> Self::Proxy {
        self.as_u64()
    }
    fn decode_proxy(&mut self, proxy: Self::Proxy) -> Result<(), DecodeErrorKind> {
        *self = ByteCount(proxy);
        Ok(())
    }
}
```

## Random (`util/random/`)
README scope (`util/random/README.md:761`): lightweight, dependency-free, non-cryptographic randomness for sampling, shuffling, and jitter; must not be used for tokens, nonces, or keys; each thread has its own seed.

API (`util/random/src/lib.rs:817`):

```rust
pub fn psuedo_shuffle<T>(slice: &mut [T]) {
    for i in (1..slice.len()).rev() {
        slice.swap(i, gen_index(i + 1));
    }
}

/// Return a value from `0..n`.
fn gen_index(n: usize) -> usize {
    (pseudo_random() % n as u64) as usize
}
```

Generator (`util/random/src/lib.rs:831`):

```rust
pub fn pseudo_random() -> u64 {
    std::thread_local! {
        static RNG: Cell<Wrapping<u64>> = Cell::new(Wrapping(prng_seed()));
    }
    fn prng_seed() -> u64 {
        static COUNTER: AtomicUsize = AtomicUsize::new(0);
        // Any non-zero seed will do
        let mut seed = 0;
        while seed == 0 {
            let mut hasher = DefaultHasher::new();
            hasher.write_usize(COUNTER.fetch_add(1, Ordering::Relaxed));
            seed = hasher.finish();
        }
        seed
    }
    RNG.with(|rng| {
        let mut x = rng.get();
        debug_assert_ne!(x.0, 0);
        x ^= x >> 12;
        x ^= x << 25;
        x ^= x >> 27;
        rng.set(x);
        x.0.wrapping_mul(0x2545_f491_4f6c_dd1d)
    })
}
```

## String core (`util/string/src/string.rs`, `format.rs`, `lib.rs`)
`INLINE_CAPACITY` and `ToReString` (`util/string/src/string.rs:1938`):

```rust
/// The maximum size of a string we can fit inline in a [`ReString`].
pub const INLINE_CAPACITY: usize = std::mem::size_of::<String>();

pub trait ToReString {
    fn to_restring(&self) -> ReString;
}
```

`ReString` representation and size invariant (`util/string/src/string.rs:1963`):

```rust
#[derive(Clone)]
pub struct ReString(Inner);

const _: () = {
    assert!(
        24 == size_of::<ReString>(),
        "ReString should be the same size as String"
    );
    assert!(
        size_of::<Option<ReString>>() == size_of::<ReString>(),
        "ReString should be the same size as Option<ReString>"
    );
};
```

Dispatch rules (`util/string/src/string.rs:2055`):

```rust
#[inline(always)]
fn dispatch_str(s: &str) -> Inner {
    if s.len() <= INLINE_CAPACITY {
        let c = CompactString::from(s);
        debug_assert!(!c.is_heap_allocated());
        Inner::Inlined(c)
    } else {
        Inner::RefCounted(Arc::from(s))
    }
}
```

| Constructor | Exact signature | Behavior |
|---|---|---|
| `new` | `pub fn new(s: impl AsRef<str>) -> Self` (`util/string/src/string.rs:2079`) | Inline if `≤ INLINE_CAPACITY`, else `Arc<str>` |
| `from_static` | `pub const fn from_static(s: &'static str) -> Self` (`util/string/src/string.rs:2087`) | Zero-copy, static pointer held in inline slot |
| `from_utf8_buf` | `pub fn from_utf8_buf<B: bytes::Buf>(buf: &mut B) -> Result<Self, std::str::Utf8Error>` (`util/string/src/string.rs:2097`) | Short stays inline, long lands in one exactly-sized `Arc<str>` |
| `from_utf8_buf_unchecked` | `pub unsafe fn from_utf8_buf_unchecked<B: bytes::Buf>(buf: &mut B) -> Self` (`util/string/src/string.rs:2121`) | Same without UTF-8 validation; caller must ensure valid UTF-8 |

`format_restring!` (`util/string/src/format.rs:944`):

```rust
#[macro_export]
macro_rules! format_restring {
    ($($arg:tt)*) => {
        $crate::ToReString::to_restring(&$crate::_format::format_args!($($arg)*))
    }
}
```

`StringLike` / `OwnedStringLike` / `RestateString` (`util/string/src/lib.rs:1366`):

```rust
pub trait StringLike: Eq + Hash + fmt::Debug + fmt::Display + AsRef<str> + Borrow<str> {
    fn as_str(&self) -> &str { self.as_ref() }
    fn as_bytes(&self) -> &[u8] { self.as_str().as_bytes() }
    fn len(&self) -> usize { self.as_str().len() }
    fn is_empty(&self) -> bool { self.as_str().is_empty() }
}
pub trait RestateString: Sized + Ord + PartialOrd + StringLike {
    type Err: std::fmt::Display;
    unsafe fn new_unchecked(s: &str) -> Self;
    unsafe fn from_restring_unchecked(s: ReString) -> Self;
    fn try_from_restring(s: ReString) -> Result<Self, Self::Err>;
    fn try_from_static(s: &'static str) -> Result<Self, Self::Err>;
    fn try_new(s: &str) -> Result<Self, Self::Err>;
    fn try_from_arc(s: &Arc<str>) -> Result<Self, Self::Err>;
    fn to_restring(&self) -> ReString;
    fn into_restring(self) -> ReString;
}
```

| `RestateString` method | Input | Allocation behavior per doc table (`util/string/src/lib.rs:1426`) |
|---|---|---|
| `try_new` | `&str` | Inlines if `≤ INLINE_CAPACITY`, else fresh `Arc<str>` |
| `try_from_static` | `&'static str` | Zero-copy, keeps static pointer |
| `try_from_arc` | `&Arc<str>` | Refcount bump, no string allocation |
| `try_from_restring` | `ReString` | No allocation, consumes representation |

## String interning (`util/string/src/interned.rs`)
Pool and trait (`util/string/src/interned.rs:1008`):

```rust
pub(crate) type InternPool = RefCell<HashSet<ReString>>;
pub(crate) trait Internable: RestateString {
    fn intern_pool() -> &'static LocalKey<InternPool>;
}
```

Type (`util/string/src/interned.rs:1043`):

```rust
#[derive(Clone, Eq, PartialEq, Hash, Ord, PartialOrd, Default)]
pub struct Interned<S>(S);
```

Insert path (`util/string/src/interned.rs:1198`):

```rust
pub(crate) fn try_get_or_intern<S: Internable>(s: &str) -> Result<Interned<S>, S::Err> {
    // Short strings stay inline inside `ReString` — no allocation, no interner
    // lookup needed.
    if s.len() <= crate::string::INLINE_CAPACITY {
        return Ok(Interned(S::try_new(s)?));
    }
    S::intern_pool().with_borrow_mut(|pool| {
        if let Some(found) = pool.get(s) {
            Ok(Interned(unsafe { S::from_restring_unchecked(found.clone()) }))
        } else {
            let inner = S::try_new(s)?;
            pool.insert(inner.to_restring());
            Ok(Interned(inner))
        }
    })
}
```

Documented rules in the chunk (`util/string/src/interned.rs:982`): one canonical `ReString` per distinct value per thread; short strings bypass the interner; already-owned `Arc<str>`/`ReString`/`String`/`'static str` constructors wrap without consulting it; entries pin memory for process lifetime with no clear operation; `Send + Sync` via inner `Arc` but each thread interns separately.

This file was truncated in the chunk at `util/string/src/interned.rs:1330` (`... (truncated, 14349 more characters)`); bilrost decoding bodies below that point are not covered here.

## Validated strings (`util/string/src/restricted_value.rs`)
Limit and errors (`util/string/src/restricted_value.rs:1579`):

```rust
/// Maximum length of a restricted value in bytes.
pub const MAX_LEN: usize = 36;

pub enum RestrictedValueError {
    Empty,
    Invalid,
    Utf8Error(std::str::Utf8Error),
    TooLong { len: usize, max: usize },
}
```

Validator (`util/string/src/restricted_value.rs:1616`):

```rust
pub fn validate(s: &str) -> Result<(), RestrictedValueError> {
    const TABLE: [bool; 256] = build_table();
    const fn build_table() -> [bool; 256] {
        let mut t = [false; 256];
        let mut i = 0u16;
        while i < 256 {
            let b = i as u8;
            t[i as usize] = b.is_ascii_alphanumeric() || b == b'_' || b == b'.' || b == b'-';
            i += 1;
        }
        t
    }
    if s.is_empty() { return Err(RestrictedValueError::Empty); }
    if s.len() > MAX_LEN {
        return Err(RestrictedValueError::TooLong { len: s.len(), max: MAX_LEN });
    }
    if !s.as_bytes().iter().all(|&b| TABLE[b as usize]) {
        return Err(RestrictedValueError::Invalid);
    }
    Ok(())
}
```

Wrapper (`util/string/src/restricted_value.rs:1655`):

```rust
#[derive(Clone, Eq, PartialEq, Hash, PartialOrd, Ord)]
pub struct RestrictedValue<S>(S);

impl<S: StringLike> RestrictedValue<S> {
    pub fn new(s: S) -> Result<Self, RestrictedValueError> {
        validate(s.as_ref())?;
        Ok(Self(s))
    }
    pub unsafe fn new_unchecked(s: S) -> Self { Self(s) }
}
```

`RestrictedValue<ReString>` implements `RestateString` with `validate(&s)` in `try_from_restring`/`try_from_static`/`try_new`/`try_from_arc`, and `Internable` with a 20,000-capacity thread-local pool (`util/string/src/restricted_value.rs:1671`).

## Time (`util/time/`)
Re-exports (`util/time/src/lib.rs:2709`):

```rust
pub mod duration;
pub use duration::{DurationExt, FriendlyDuration, NonZeroFriendlyDuration};
```

Core types (`util/time/src/duration.rs:2541`):

```rust
#[derive(Clone, Copy, Debug, PartialEq, Eq, PartialOrd, Ord, Hash, Default)]
#[repr(transparent)]
pub struct Duration<const CAN_BE_ZERO: bool = true>(StdDuration);

/// A duration that's allowed to be zero
pub type FriendlyDuration = Duration<true>;
/// A non-zero friendly duration is just a duration with a zero check
pub type NonZeroFriendlyDuration = Duration<false>;
```

Extension trait (`util/time/src/duration.rs:2384`):

```rust
pub trait DurationExt {
    fn friendly(&self) -> FriendlyDuration;
    fn friendly_non_zero(&self) -> Option<NonZeroFriendlyDuration>;
    fn add_jitter(self, factor: f32) -> Self;
    fn jitter(self, factor: f32) -> Self;
}
```

Jitter semantics from docs (`util/time/src/duration.rs:2394`): `add_jitter(factor)` adds a random duration from 3ms to `max_multiplier * duration` (minimum +3ms to avoid zero-ending harmonics); `jitter(factor)` samples uniformly from `[self * (1 - factor), self * (1 + factor)]`, lower bound clamped to zero. Both use microsecond granularity and wide-multiply `u64` mapping to avoid modulo bias (`util/time/src/duration.rs:2481`).

Display styles (`util/time/src/duration.rs:2416`):

```rust
pub struct Days;
pub struct Seconds;
pub struct Hms;
pub struct Iso8601;
pub trait Style: private::Sealed {
    fn print_span(span: &Span, f: &mut std::fmt::Formatter<'_>) -> std::fmt::Result;
}
```

Parsing uses `jiff::Span` supporting human-friendly and ISO8601 inputs, days as largest unit at 24 hours, converting to `std::time::Duration` (`util/time/src/duration.rs:2534`). `FriendlyDuration::ZERO`, `new`, `from_millis`/`from_secs`/`from_micros`, `to_non_zero`/`to_non_zero_std`, and `NonZeroFriendlyDuration::new_unchecked`/`from_millis_unchecked`/`from_secs_unchecked` plus `TryFrom<StdDuration>` zero-rejection are defined at (`util/time/src/duration.rs:2625`).

This file was truncated in the chunk at `util/time/src/duration.rs:2692` (`... (truncated, 18086 more characters)`); span-conversion, serde/schema, and test bodies below that point are not covered here. `util/string/src/string.rs` was likewise truncated at `util/string/src/string.rs:2303` (`... (truncated, 18247 more characters)`).

## Manifests and features
| Crate | Features | Key dependencies |
|---|---|---|
| `restate-util-bytecount` (`util/bytecount/Cargo.toml:9`) | `default = []`, `serde = ["dep:serde_core"]`, `schema = ["dep:schemars"]`, `bilrost = ["dep:bilrost"]` (`util/bytecount/Cargo.toml:18`) | `bytesize`, `serde_with`, `restate-util-string`, optional `bilrost`/`schemars`/`serde_core` |
| `restate-util-random` (`util/random/Cargo.toml:741`) | No features | `restate-workspace-hack` only |
| `restate-util-string` (`util/string/Cargo.toml:863`) | `serde`, `bytes`, `bilrost`, `opentelemetry`, `metrics`, `bytestring` (`util/string/Cargo.toml:873`) | `compact_str` with `std`, `ahash`, `hashbrown`, optional `bytes`/`bytestring`/`bilrost`/`serde_core`/`metrics`/`opentelemetry` |
| `restate-util-time` (`util/time/Cargo.toml:2309`) | `default = ["serde", "schema", "serde_with"]`, `schema`, `serde` (`util/time/Cargo.toml:2319`) | `jiff`, `rand`, `thiserror`, optional `schemars`/`serde`/`serde_json`/`serde_with` |

**Covers:** `util/` — `bytecount/Cargo.toml`, `bytecount/src/bilrost_encoding.rs`, `bytecount/src/lib.rs`, `bytecount/src/schema.rs`, `bytecount/src/serde.rs`, `random/Cargo.toml`, `random/README.md`, `random/src/lib.rs`, `string/Cargo.toml`, `string/src/format.rs`, `string/src/interned.rs` (truncated), `string/src/lib.rs`, `string/src/restricted_value.rs`, `string/src/string.rs` (truncated), `time/Cargo.toml`, `time/src/duration.rs` (truncated), `time/src/lib.rs`
