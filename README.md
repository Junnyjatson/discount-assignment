# Discount Calculator Assignment (Python)

Beginner-friendly repository for a simple function and script that apply a discount if it's **20% or higher**.

## What the program must do
1. Create a function `calculate_discount(price, discount_percent)` that returns the **final price** after discount **only if** `discount_percent >= 20`. Otherwise, return the **original price**.
2. Prompt the user for the original price and discount percent.
3. Print the final price (or the original price if no discount applies).

---

## Quick start (run the script)

```bash
python discount_calculator.py
```
Then follow the prompts, e.g. enter `100` for price and `25` for discount to see `75.00`.

**Examples**
```
Input: price=100, discount=25  -> Output: 75.00
Input: price=100, discount=10  -> Output: 100.00  (no discount applied)
```

---

## Step-by-step (beginner guide)

Open `discount_calculator.py` to follow along.

1. **Define the function**
   ```python
   def calculate_discount(price, discount_percent):
       if discount_percent >= 20:
           return price * (1 - discount_percent / 100)
       return price
   ```
   - If the percentage is 20 or more, we reduce the price by that percentage.
   - Otherwise, we just return the original price.

2. **Ask the user for input**
   ```python
   price_input = input("Enter the original price: ")
   discount_input = input("Enter the discount percentage: ")
   ```
   - `input()` reads text. We convert it to numbers with `float(...)`.

3. **Convert and (lightly) validate**
   ```python
   price = float(price_input)
   discount_percent = float(discount_input)
   ```
   - This will raise an error if someone types non-numeric text. Our script catches that and asks again.

4. **Call the function and print**
   ```python
   final_price = calculate_discount(price, discount_percent)
   print(f"Final price: {final_price:.2f}")
   ```
   - `:.2f` formats the number to two decimal places (e.g., `75.00`).

5. **Why the result can equal the original price**
   - If `discount_percent < 20`, we **don’t** apply the discount and just print the original price.

---

## Extra notes
- We include simple loops to re-prompt until you enter valid numbers.
- We also prevent negative prices and discount percentages below 0 or above 100.

---

## How to create a GitHub repo and submit your link

### Option A — Using the GitHub website (easiest)
1. Go to **github.com** → **New** repository.
2. Name it **discount-assignment** (Public).
3. Click **Create repository**.
4. On the repo page, click **Add file → Upload files**.
5. Drag in these files from this folder:
   - `discount_calculator.py`
   - `README.md`
   - `discount_walkthrough.ipynb`
   - `.gitignore`
6. Scroll down → **Commit changes**.
7. Your submission link will look like:
   `https://github.com/<your-username>/discount-assignment`

### Option B — Using Git on your computer
From inside the project folder:
```bash
git init
git add .
git commit -m "Initial commit: discount calculator assignment"
git branch -M main
git remote add origin https://github.com/<your-username>/discount-assignment.git
git push -u origin main
```
Submit the repo link shown on GitHub.

---

## What to screenshot (if required)
- Your GitHub repo page showing the files above.
- Your terminal after running `python discount_calculator.py` twice (one with discount >= 20 and one with < 20).

