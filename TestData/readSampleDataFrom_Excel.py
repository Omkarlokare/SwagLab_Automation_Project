

import openpyxl

workbook = openpyxl.load_workbook("C:\\Users\\lokar\\PycharmProjects\\Automation_Projects\\SwagLab_Automation_Project\\TestData\\sampleData.xlsx")
sheet=workbook["SwagLab"]

print(sheet.cell(2,2).value)

