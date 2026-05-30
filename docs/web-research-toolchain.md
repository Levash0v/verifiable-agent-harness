# Web research toolchain

Web research should be a toolchain, not a single browser action.

## Pipeline

```text
SearXNG → fetch/extract → browser automation → Chrome/TinyFish escalation → source validation
```

## Layers

1. **SearXNG**  
   First-pass search backend. Finds candidate sources quickly and cheaply.

2. **fetch/extract**  
   Pulls clean text from known URLs. Prefer this for static pages and documentation.

3. **browser automation**  
   Use when a page requires JavaScript, interaction, forms, or dynamic content.

4. **Chrome/TinyFish escalation**  
   Use heavier browser/agent tooling only when simple search/extraction is not enough.

5. **source validation**  
   Compare sources before using the result. Do not treat the first hit as truth.

## Principle

Search is not “Google and summarize.”

The agent should:

1. find candidates;
2. extract usable evidence;
3. compare sources;
4. cite or store only what is needed;
5. route durable learning to the correct layer.
