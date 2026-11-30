from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill
p = r'D:\Charge_IN App\Phase 3 Test Cases\Charge_IN_Phase3_App_TestCases.xlsx'
wb = load_workbook(p); ws = wb['Phase 3 App Test Cases']
res = {
 'P3-020': ('PASS', "Available quick toggle ALONE works: tapping Available removes all Unavailable pins (evidence P3-020_1). "
                     "The earlier failure was caused by a modal filter applied on top - see P3-021."),
 'P3-021': ('FAIL', "BUG (filter sync / 3.i): quick 'Available' and the modal Availability are NOT in sync. "
                    "Repro: 1) tap Available -> unavailable pins hidden; 2) open Filter -> modal 'Availability' shows "
                    "'Show All stations' ON (does not reflect the Available toggle); 3) tap Apply -> Unavailable stations "
                    "REAPPEAR on the map while the 'Available' toggle still shows active (filter badge 1). "
                    "Confirmed pin 'M&M testing' = Unavailable. Evidence: P3-021_2/3/4."),
}
red = PatternFill('solid', fgColor='FFC7CE'); green = PatternFill('solid', fgColor='C6EFCE')
for r in range(2, ws.max_row + 1):
    tc = ws.cell(r, 1).value
    if tc in res:
        st, actual = res[tc]
        ws.cell(r, 11).value = actual
        c = ws.cell(r, 12); c.value = st
        c.fill = red if st == 'FAIL' else green
        c.font = Font(name='Arial', bold=True, size=9, color='9C0006' if st == 'FAIL' else '006100')
wb.save(p)
print("saved; P3-020=PASS, P3-021=FAIL")
