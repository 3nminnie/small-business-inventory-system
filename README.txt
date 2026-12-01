================================================
  SMALL BUSINESS INVENTORY AND SALES SYSTEM
  (SBISS)
  BIC1114 - Group 15
================================================

HOW TO RUN:
1. Extract this ZIP file completely first (do not open files
   while still inside the zip).
2. Open the extracted folder in VS Code (File > Open Folder).
3. Open a terminal inside VS Code (Ctrl + `).
4. Type: python main.py
5. Press Enter.

The program will automatically create a "data" folder
and save products.json and sales.json inside it.

FILES:
main.py       - Entry point, menu, load/save data
inventory.py  - Product management (add, display, search, update, delete, restock)
sales.py      - Sales processing, discount, tax, receipt
reports.py    - All report functions
utils.py      - Shared helper functions (draw_title, draw_line, find_product, print_table)

TESTED AND CONFIRMED WORKING:
- Add / duplicate ID rejected / bad number input recovered
- Update, Delete (with confirm), Restock all working
- Record sale with correct discount tiers (0%, 5%, 10%, 15%) and 6% tax
- Oversell rejected
- All 7 reports working
- Save/load from missing or damaged files handled safely
