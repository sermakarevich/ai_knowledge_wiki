> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Javelit
**In one sentence:** The `javelit` module integrates LangGraph4j with the Javelit data-app framework by providing custom `JtComponent` UI widgets, session/cache state helpers, graph-to-image and AI-model picker utilities, and Mustache/Lit frontend templates plus demo apps.
## Key points
- Provides the `langgraph4j-javelit` Maven module (`artifactId langgraph4j-javelit`, Java 21) depending on `io.javelit:javelit:0.89.0`, `langgraph4j-core`, `plantuml-mit:1.2025.10`, and `ollama4j:1.1.6` (javelit/pom.xml:31-67).
- Describes Javelit as an open-source Java framework for data/backend engineers to deliver dynamic data apps with few lines of code, the Java alter-ego of Python Streamlit (javelit/README.md:9-13).
- Supplies typed state wrappers `JtCacheValue<T>(String key)` over `Jt.cache()` and `JtSessionValue<T>(String key)` over `Jt.sessionState()`, both with `value()`, `computeIfAbsent()`, `setValue()`, `clear()`, `ifNotPresentOrElseGet()`, `ifNotPresentOrElse()` (javelit/src/main/java/org/bsc/javelit/JtCacheValue.java:90-127, javelit/src/main/java/org/bsc/javelit/JtSessionValue.java:817-855).
- Ships four Mustache/Lit custom elements — `JtDataTable<T> extends JtComponent<Set<Integer>>`, `JtIFrame extends JtComponent<Void>`, `JtJsonEditor extends JtComponent<String>`, `JtMultiSelect extends JtComponent<Set<String>>` — each compiling `*.register.html.mustache` / `*.render.html.mustache` pairs and reporting state via `getTypeReference()` (javelit/src/main/java/org/bsc/javelit/JtDataTable.java:157-257, javelit/src/main/java/org/bsc/javelit/JtIFrame.java:316-403, javelit/src/main/java/org/bsc/javelit/JtJsonEditor.java:426-533, javelit/src/main/java/org/bsc/javelit/JtMultiSelect.java:553-622).
- Implements a two-layer spinner: outer `JtSpinner extends JtComponent<JtContainer>` (container child, `height`/`border`) delegating to `InternalSpinner<T>` which runs `onStart: Supplier<T>` in `afterUse()` and renders `onComplete: BiFunction<T,Duration,JtComponentBuilder>` into the same container (javelit/src/main/java/org/bsc/javelit/JtSpinner.java:890-1020, javelit/src/main/java/org/bsc/javelit/JtSpinner.java:1065-1073).
- Adds LangGraph-specific helpers: `JtPlantUMLImage.build(GraphRepresentation)` renders PlantUML to a base64 PNG `data:` URL via `SourceStringReader`/`FileFormat.PNG` and returns `Optional<ImageComponent.Builder>`, while `JtSelectAiModel.get()` builds a cloud/local model picker returning `Optional<Model>` (javelit/src/main/java/org/bsc/javelit/JtPlantUMLImage.java:645-668, javelit/src/main/java/org/bsc/javelit/JtSelectAiModel.java:714-801).
- Includes five runnable demo apps under `src/test/java` (`JtDataTableApp`, `JtIFrameApp`, `JtJsonEditorApp`, `JtMultiSelectApp`, `JtSpinnerTestApp`) showing builder usage such as `.singleSelection()`, `.uri(...)`, `.disabled(true)`, `.overlay()` (javelit/src/test/java/JtDataTableApp.java:2533-2549, javelit/src/test/java/JtIFrameApp.java:2576-2579, javelit/src/test/java/JtJsonEditorApp.java:2612-2626, javelit/src/test/java/JtMultiSelectApp.java:2695-2709, javelit/src/test/java/JtSpinnerTestApp.java:2745-2766).
---
## Purpose and build
Integration with the Javelit project (javelit/README.md:9-17):
```md
This module concerns integration with [Javelit] project. [Javelit] is an **open-source Java framework** designed for **data and backend engineers**.
[Javelit]: https://javelit.io
```
Maven coordinates and dependencies (javelit/pom.xml:25-67):
```xml
<artifactId>langgraph4j-javelit</artifactId>
<name>langgraph4j::javelit</name>
<description>Langgraph4j Javelit Integration</description>
<maven.compiler.source>21</maven.compiler.source>
```
| Dependency | Version |
|---|---|
| `io.javelit:javelit` | `0.89.0` |
| `org.bsc.langgraph4j:langgraph4j-core` | `${project.version}` (1.9.3 parent) |
| `net.sourceforge.plantuml:plantuml-mit` | `1.2025.10` |
| `io.github.ollama4j:ollama4j` | `1.1.6` |
## Cache and session state
`JtCacheValue` wraps `Jt.cache()` (javelit/src/main/java/org/bsc/javelit/JtCacheValue.java:90-113):
```java
public record JtCacheValue<T>(String key ) {
    public Optional<T> value() {
        return Optional.ofNullable( (T) Jt.cache().get( key() ));
    }
    public T computeIfAbsent( Function<String, T> getter ) {
        return (T)Jt.cache().computeIfAbsent( key(), getter);
    }
    public void setValue( T value ) {
        Jt.cache().put( key(), value );
    }
    public Optional<T> clear() {
        return Optional.ofNullable((T)Jt.cache().remove( key() ));
    }
```
`JtSessionValue` is the same shape over `Jt.sessionState()` (javelit/src/main/java/org/bsc/javelit/JtSessionValue.java:817-841):
```java
public record JtSessionValue<T>(String key )  {
    public Optional<T> value() {
        return Optional.ofNullable( (T) Jt.sessionState().get( key() ));
    }
    public T computeIfAbsent( Function<String, T> getter ) {
        return (T)Jt.sessionState().computeIfAbsent( key(), getter);
    }
```
Both add conditional helpers (javelit/src/main/java/org/bsc/javelit/JtCacheValue.java:115-127, javelit/src/main/java/org/bsc/javelit/JtSessionValue.java:843-855):
```java
public <R> R ifNotPresentOrElseGet(Function<JtCacheValue<T>, R> eval, Supplier<R> defaultValue )
public <R> R ifNotPresentOrElse(Function<JtCacheValue<T>, R> eval, R defaultValue )
```
## Data table (`JtDataTable`)
`JtDataTable<T> extends JtComponent<Set<Integer>>` returns selected row indexes (javelit/src/main/java/org/bsc/javelit/JtDataTable.java:157-163):
```java
public enum SelectionMode { SINGLE, MULTIPLE }
```
Builder config (javelit/src/main/java/org/bsc/javelit/JtDataTable.java:173-219):
| Builder method | Type / default |
|---|---|
| `builder(List<T> data)` | entry point; `data` required |
| `column(String name, Function<T,String> column)` | accumulates into `LinkedHashMap`; at least one required (`checkArgument(!columns.isEmpty())`) |
| `selectionMode(SelectionMode)` | default `MULTIPLE`; shortcuts `singleSelection()`, `multipleSelection()` |
| `height(String)` / `height(int)` | `int` formats as `"%dpx"`; optional |
| `build()` | `requireNonNull(data)`, then `new JtDataTable<>(this)` |
Template binding serializes columns/data for Lit (javelit/src/main/java/org/bsc/javelit/JtDataTable.java:260-287):
```java
String getColumnsJson() { return toJson(columns.keySet()); }
String getDataJson() { /* maps each row through columns functions, then toJson(result) */ }
String getSelectionMode() { return selectionMode.name().toLowerCase(Locale.ROOT); }
```
Render element (javelit/src/main/resources/DataTable.render.html.mustache:1467-1473):
```html
<jt-data-table
        columns="{{ columnsJson }}"
        data="{{ dataJson }}"
        height="{{height}}"
        component-key="{{getInternalKey}}"
        selection-mode="{{selectionMode}}">
</jt-data-table>
```
Frontend is a `jt-data-table` Lit element with `columns`, `data`, `height`, `component-key`, `selection-mode` properties, single (`radio`) vs multiple (`checkbox`) selection, `toggleRow`/`onSelectAllClick`, keyboard handling (`Space`/`Enter`), and `window.javelit.sendComponentUpdate(componentKey, _selectedRows)` on `onUpdated` (javelit/src/main/resources/DataTable.register.html.mustache:1270-1287, javelit/src/main/resources/DataTable.register.html.mustache:1412-1436).
Demo (javelit/src/test/java/JtDataTableApp.java:2533-2539):
```java
var result = JtDataTable.builder(data)
        .singleSelection()
        .height("20vh")
        .column("Name", DataItem::name)
        .column("Age", ( v ) -> Objects.toString(v.age()))
        .column("Address", DataItem::address)
        .use();
```
## IFrame (`JtIFrame`)
`JtIFrame extends JtComponent<Void>` embeds an external URL, pinned to `JtContainer.MAIN` with default height `100%` (javelit/src/main/java/org/bsc/javelit/JtIFrame.java:316-380):
```java
protected JtIFrame(@NonNull Builder builder) {
    super(builder, null, null, JtContainer.MAIN);
    this.uri = builder.uri;
    this.height = ofNullable(builder.height).orElse("100%");
}
public String uriAsString() { return uri.toString(); }
```
| Builder method | Notes |
|---|---|
| `uri(URI)` / `uri(URL)` / `uri(String)` | `String` goes via `new URL(url)`; `URL` via `toURI()`; `IllegalArgumentException` on `MalformedURLException`/`URISyntaxException` |
| `height(String)` / `height(int)` | `int` formats as `"%dpx"` |
Render element (javelit/src/main/resources/IFrame.render.html.mustache:1528-1532):
```html
<jt-iframe uri="{{uriAsString}}" height="{{height}}" component-key="{{getInternalKey}}"></jt-iframe>
```
Frontend `jt-iframe` Lit element sets `--height` on update and renders `<iframe src="${this.uri}">` borderless full-size (javelit/src/main/resources/IFrame.register.html.mustache:1484-1518). Demo (javelit/src/test/java/JtIFrameApp.java:2576-2579):
```java
JtIFrame.builder().height("100vh").uri("https://langgraph4j.github.io/langgraph4j/").use();
```
## JSON editor (`JtJsonEditor`)
JSON-Schema-driven editor backed by the Jedison web component library (javelit/src/main/java/org/bsc/javelit/JtJsonEditor.java:423-435):
```java
REGISTER_TEMPLATE = mustacheFactory.compile("JtJsonEditor.register.html.mustache");
RENDER_TEMPLATE = mustacheFactory.compile("JtJsonEditor.render.html.mustache");
```
| Builder method | Constraint |
|---|---|
| `json(String json)` | required (`requireNonNull` in setter and `build()`); also passed as initial value `super(builder, builder.json, null)` |
| `schema(String schema)` | required |
| `disabled(boolean disabled)` | "Prevents users from changing the JSON value." |
| `width(String)` / `width(int)` | `int` formats as `"%dpx"`; optional |
Render element (javelit/src/main/resources/JtJsonEditor.render.html.mustache:2148-2156):
```html
<jt-json-editor value="{{json}}" schema="{{schema}}" component-key="{{getInternalKey}}" width="{{width}}" {{#disabled}} disabled {{/disabled}}></jt-json-editor>
```
Frontend imports `Jedison from 'https://cdn.jsdelivr.net/npm/jedison@1.23.1/dist/esm/jedison.js'` with JSON-converter `value`/`schema` attributes plus `disabled`, `width`, `component-key` (javelit/src/main/resources/JtJsonEditor.register.html.mustache:1788-1814). Note: this register template (493 lines) was truncated in the chunk after the modal-dialog CSS (chunk line 2142: `... (truncated, 3953 more characters)`), so event/update wiring below that point is not covered here.
Demo (javelit/src/test/java/JtJsonEditorApp.java:2612-2626):
```java
String editedJson = JtJsonEditor.builder().json(value).schema(schema).use();
JtJsonEditor.builder().json(value).schema(schema).disabled(true).use();
```
## Multi-select (`JtMultiSelect`)
`JtMultiSelect extends JtComponent<Set<String>>`, initial value `Set.of()` (javelit/src/main/java/org/bsc/javelit/JtMultiSelect.java:553-598):
```java
protected JtMultiSelect(@Nonnull Builder builder) {
    super(builder, Set.of(), null);
    this.initialItems = builder.items;
    this.disabled = builder.disabled;
}
public String getItemsJson() { return toJson(initialItems); }
```
| Builder method | Notes |
|---|---|
| `items(Set<String> items)` | stored as `initialItems`, serialized via `getItemsJson()` |
| `disabled(boolean disabled)` | forwarded to template `{{#disabled}} disabled {{/disabled}}` |
Render element (javelit/src/main/resources/MultiSelect.render.html.mustache:2486-2492):
```html
<jt-multi-select items="{{itemsJson}}" component-key="{{getInternalKey}}" {{#disabled}} disabled {{/disabled}}></jt-multi-select>
```
Frontend `jt-multi-select` Lit listbox supports `_toggle`, `_selectAll`/`_clearAll`/`_toggleAll`, arrow/`Home`/`End`/`Ctrl+A` keyboard nav, and `window.javelit.sendComponentUpdate(componentKey, _selected)` on `onUpdated` (javelit/src/main/resources/MultiSelect.register.html.mustache:2329-2354, javelit/src/main/resources/MultiSelect.register.html.mustache:2389-2427). Demo (javelit/src/test/java/JtMultiSelectApp.java:2695-2699):
```java
var result = JtMultiSelect.builder().key("multiSelect1").disabled( disabled ).items( Set.of( "one", "two", "three", "four", "five") ).use();
```
## Spinner (`JtSpinner` + `InternalSpinner`)
Inner worker `InternalSpinner<T> extends JtComponent<T>` holds markdown message plus callbacks (javelit/src/main/java/org/bsc/javelit/JtSpinner.java:903-919):
```java
final String message; final boolean showTime; final boolean overlay;
final Supplier<T> onStart;
final BiFunction<T,Duration,JtComponentBuilder<?,?,?>> onComplete;
```
Its `afterUse` executes synchronously and swaps in the completion component (javelit/src/main/java/org/bsc/javelit/JtSpinner.java:1001-1020):
```java
protected void afterUse(@Nonnull JtContainer container) {
    if( onStart != null ) {
        final var start = Instant.now();
        var result = onStart.get();
        super.setCurrentValue(result);
        if( onComplete != null ) {
            final var duration = Duration.between(start, Instant.now());
            var componentBuilder = onComplete.apply(result, duration);
            componentBuilder.use(container);
        }
    }
}
```
Outer `JtSpinner` is a `JtComponent<JtContainer>` container proxy: `beforeUse` creates `container.inPlaceChild(getInternalKey())`, `afterUse` mounts the inner spinner there; `register`/`render` reuse `components/layout/ContainerComponent.*` templates and require `use()` first (javelit/src/main/java/org/bsc/javelit/JtSpinner.java:1045-1079).
| `JtSpinner.Builder` option | Default / rule |
|---|---|
| `message(@Language("markdown") String)` | markdown, converted via `markdownToHtml(builder.message, true)` |
| `onStart(Supplier<T>)` / `onComplete(BiFunction<T,Duration,JtComponentBuilder>)` | optional; untyped storage with casts in `JtSpinner` constructor |
| `showTime(boolean)` | default `true` |
| `overlay()` | no-arg, sets `overlay=true` (vs inner builder's `overlay(boolean)`) |
| `height(Integer)` / `border(Boolean)` | `build()` defaults `border = (height != null)` when unset |
Render element (javelit/src/main/resources/InternalSpinner.render.html.mustache:1775-1780):
```html
<jt-spinner active="true" message="{{message}}" {{#showTime}}showTime="{{showTime}}"{{/showTime}} {{#overlay}}overlay="{{overlay}}"{{/overlay}}></jt-spinner>
```
Frontend `jt-spinner` shows animated spinner with elapsed timer (`requestAnimationFrame`) and `overlay-wrapper` vs `inline-wrapper` modes (javelit/src/main/resources/InternalSpinner.register.html.mustache:1688-1733, javelit/src/main/resources/InternalSpinner.register.html.mustache:1735-1766). Callback-style demo (javelit/src/test/java/JtSpinnerTestApp.java:2745-2758) vs manual-container demo (javelit/src/test/java/JtSpinnerTestApp.java:2763-2776):
```java
JtSpinner.builder().message("**this is the spinner test**")
    .onStart(() -> { Thread.sleep(1000 * 5); return "my result"; })
    .onComplete((result, elapsed) -> Jt.info("**Completed in** %ds".formatted(elapsed.toSeconds())))
    .overlay().use();
var spinner = JtSpinner.builder().message("**this is the spinner test**").overlay().use();
Jt.info("**Completed in** %ds".formatted(elapsed.toSeconds())).use(spinner);
```
## Graph image and model picker
`JtPlantUMLImage.build(GraphRepresentation)` (javelit/src/main/java/org/bsc/javelit/JtPlantUMLImage.java:645-668):
```java
static Optional<ImageComponent.Builder> build( GraphRepresentation representation  ) {
    if( representation == null || representation.content() == null ) {
        Jt.error("plantuml representation is null").use();
        return Optional.empty();
    }
    var reader = new SourceStringReader(representation.content());
    try (ByteArrayOutputStream out = new ByteArrayOutputStream(1024 * 1024 )) {
        reader.outputImage(out, new FileFormatOption(FileFormat.PNG, true ) );
        var base64Image = Base64.getEncoder().encodeToString(out.toByteArray());
        var url =  "data:%s;base64,%s".formatted( FileFormat.PNG.getMimeType(),  base64Image );
        return Optional.of(Jt.image( url ));
    } catch (IOException e) {
        Jt.error("error processing plantuml representation %s".formatted(e.getMessage())).use();
        return Optional.empty();
    }
}
```
`JtSelectAiModel` picker (javelit/src/main/java/org/bsc/javelit/JtSelectAiModel.java:687-713):
```java
record Model( Provider provider, String name, Map<String,String> attributes ) {
    public enum Provider { OLLAMA, OPENAI, GITHUB, VERTEX }
    public String apiKeyPlaceholder() { /* OPENAI->"OpenAI Api Key", OLLAMA->"", VERTEX->"Google Cloud Project Id", GITHUB->"Github Model Token" */ }
    public String toString() { return "%s:%s".formatted( provider.name().toLowerCase(), name ); }
}
```
`get()` flow (javelit/src/main/java/org/bsc/javelit/JtSelectAiModel.java:714-801): `Jt.toggle("Select Cloud/Local Model")` switches branches; cloud offers `gpt-4o-mini` (OpenAI/GitHub) and `gemini-2.5-pro` (Vertex) via `Jt.radio`, collects password `Jt.textInput("API KEY:")` (plus GCP location for Vertex) and returns env-mapped attributes (`OPENAI_API_KEY`, `GITHUB_MODELS_TOKEN`, `GOOGLE_CLOUD_PROJECT`+`GOOGLE_CLOUD_LOCATION`); local pings `new Ollama("http://localhost:11434/")` (cached as `"ollama"`), lists models filtered to `tools`-capable ones, and returns the `Jt.radio` choice; any empty key / unreachable Ollama / throwable yields `Jt.error(...).use()` + `Optional.empty()`.
**Covers:** `javelit/README.md`, `javelit/pom.xml`, `javelit/src/main/java/org/bsc/javelit/JtCacheValue.java`, `JtDataTable.java`, `JtIFrame.java`, `JtJsonEditor.java`, `JtMultiSelect.java`, `JtPlantUMLImage.java`, `JtSelectAiModel.java`, `JtSessionValue.java`, `JtSpinner.java`, `javelit/src/main/resources/DataTable.register.html.mustache`, `DataTable.render.html.mustache`, `IFrame.register.html.mustache`, `IFrame.render.html.mustache`, `InternalSpinner.register.html.mustache`, `InternalSpinner.render.html.mustache`, `JtJsonEditor.register.html.mustache` (truncated in chunk), `JtJsonEditor.render.html.mustache`, `MultiSelect.register.html.mustache`, `MultiSelect.render.html.mustache`, `javelit/src/test/java/JtDataTableApp.java`, `JtIFrameApp.java`, `JtJsonEditorApp.java`, `JtMultiSelectApp.java`, `JtSpinnerTestApp.java`
