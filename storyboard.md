# Storyboard — Gaussian Elimination (Step-by-Step Teaching Animation)

**Format:** 1920 × 1080 (16:9, 60 fps MP4)  
**Target Duration:** ~300 seconds (~5 minutes; maximum 7 minutes)  
**Style:** Continuous classroom-board teaching flow (no `"Scene 1"`, `"Phase 1"`, or `"Step 1"` headings)

---

## Visual Style & Color Coding

| Role | Color | Hex |
| :--- | :--- | :--- |
| Canvas Background | Deep Charcoal-Navy | `#0B0F17` |
| Panel Fill / Border | Dark Slate | `#131B29` / `#2D3A4F` |
| Equations & Primary Text | Crisp White | `#F8FAFC` |
| Pivot Elements & Headers | Cyan | `#22D3EE` |
| Active Row & Operations | Orange | `#FB923C` |
| Final Results & Checks | Green | `#4ADE80` |

---

## 1. Opening Title Screen (~10s)
- **Upper-middle (`y = +1.80`):** Large bold title **`GAUSSIAN ELIMINATION`**.
- **Center below title (`y = -0.35`, with noticeable vertical spacing):**
  - `Name: Anuj Raghuwanshi`
  - `URN: E25B070809`
  - `Batch: Hopper (Debugger)`
- Subtle fade-in, steady hold, smooth fade-out.

## 2. Original Equations & Augmented Matrix (~43s)
- Display the original system (`x + y + z = 6`, `2x + y + 3z = 13`, `x + 2y + z = 8`) and state the goal of solving for `x, y, z`.
- Reveal implicit `1` coefficients and convert each equation row-by-row into the augmented matrix:
  `[[1, 1, 1 | 6], [2, 1, 3 | 13], [1, 2, 1 | 8]]`.
- Annotate Coefficients (`A`), Constants (`b`), column variables, and note the three valid row operations that preserve the solution.
- Smoothly slide the matrix into the left workspace.

## 3. Identifying the First Pivot (~22s)
- Highlight `(1, 1) = 1` in **Cyan** as the First Pivot.
- Explain that the objective is to make every entry below this pivot zero (`2` in Row 2 and `1` in Row 3, highlighted in **Orange**) before performing any transformation.

## 4. Eliminate Row 2 Below First Pivot (`R₂ → R₂ − 2R₁`) (~40s)
- Highlight Row 2 in **Orange** with curved arrow `R₁ → R₂`.
- Display explicit arithmetic:
  `[2, 1, 3, 13] − 2[1, 1, 1, 6] = [2, 1, 3, 13] − [2, 2, 2, 12] = [0, −1, 1, 1]`.
- Animate Row 2 updating **one element at a time** (`2 → 0`, `1 → −1`, `3 → 1`, `13 → 1`) to yield `[[1, 1, 1 | 6], [0, −1, 1 | 1], [1, 2, 1 | 8]]`.
- Highlight `(2, 1) = 0` in **Green**.

## 5. Eliminate Row 3 Below First Pivot (`R₃ → R₃ − R₁`) (~37s)
- Highlight Row 3 in **Orange** with curved arrow `R₁ → R₃`.
- Display explicit arithmetic:
  `[1, 2, 1, 8] − [1, 1, 1, 6] = [0, 1, 0, 2]`.
- Animate Row 3 updating **one element at a time** (`1 → 0`, `2 → 1`, `1 → 0`, `8 → 2`) to yield `[[1, 1, 1 | 6], [0, −1, 1 | 1], [0, 1, 0 | 2]]`.
- Highlight the entire Column 1 (`[1, 0, 0]`) in **Green** showing both entries below Pivot 1 are now zero.

## 6. Second Pivot (`−1`) & Eliminate Row 3 (`R₃ → R₃ + R₂`) (~49s)
- Highlight `(2, 2) = −1` in **Cyan** as the Second Pivot and highlight `(3, 2) = 1` below it in **Orange**.
- Apply `R₃ → R₃ + R₂` with explicit arithmetic:
  `[0, 1, 0, 2] + [0, −1, 1, 1] = [0, 0, 1, 3]`.
- Animate Row 3 updating **element by element** to yield `[[1, 1, 1 | 6], [0, −1, 1 | 1], [0, 0, 1 | 3]]`.
- Highlight `(3, 2) = 0` in **Green** below Pivot 2.

## 7. Upper Triangular Matrix (~21s)
- Highlight diagonal pivots (`1, −1, 1`) in **Cyan**, draw the diagonal staircase, and highlight all three zeros below the diagonal in **Green**.
- Explain why it is called an upper triangular matrix and how it enables bottom-up solving.

## 8. Back Substitution (~47s)
- Keep the upper triangular matrix on top-left and **Solved Unknowns** on bottom-left.
- Solve sequentially from bottom row up:
  - Row 3: `0x + 0y + 1z = 3` → **`z = 3`**
  - Row 2: `−y + z = 1` → `−y + 3 = 1` → `−y = −2` → **`y = 2`**
  - Row 1: `x + y + z = 6` → `x + 2 + 3 = 6` → **`x = 1`**

## 9. Final Solution, Verification & Summary (~31s)
- Display `\boxed{x = 1, y = 2, z = 3}` in **Green**.
- Verify in all three original equations with green checkmarks (`✓`):
  - `1 + 2 + 3 = 6 ✓`
  - `2(1) + 2 + 3(3) = 13 ✓`
  - `1 + 2(2) + 3 = 8 ✓`
- Close with a 3-point summary of Gaussian Elimination.
