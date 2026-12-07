# LeetCode Private Practice

Polyglot workspace for practicing LeetCode problems across **TypeScript**, **Python**, and (optionally later) **C#**.

## Structure

```text
├── typescript/         # TypeScript solutions, helpers, and Vitest tests
│   ├── src/helpers/
│   ├── src/problems/
│   └── tests/
├── python/             # Python solutions, helpers, and pytest tests
│   ├── src/helpers/
│   ├── src/problems/
│   └── tests/
└── csharp/             # (Future) .NET solution + xUnit tests
```

## TypeScript

```powershell
cd typescript
npm install

# Run tests
npm test
npm run test:watch

# Type-check all files
npm run typecheck

# Run a single file directly
npx tsx src/problems/MedianFinder.ts
```

## Python

```powershell
cd python
uv sync

# Run tests
uv run pytest

# Run a single file directly
uv run src/problems/p0001_two_sum.py
```

## Naming Convention (New Problems)

- **TypeScript**: `src/problems/p0295-median-finder.ts` & `tests/p0295-median-finder.test.ts`
- **Python**: `src/problems/p0295_median_finder.py` & `tests/test_p0295_median_finder.py`
- **C# (future)**: `LeetCode.Solutions/Problems/P0295_MedianFinder.cs` & `LeetCode.Tests/Problems/P0295_MedianFinderTests.cs`
