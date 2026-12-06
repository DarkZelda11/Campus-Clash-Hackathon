from excel_tools import load_workbook 
workbook = load_workbook()
print ("Successfully connected to AURA's database!")
print ("Available worksheets:")
for sheet in workbook.sheetnames:
    print("-", sheet)