import openpyxl

from TestData.readSampleDataFrom_Excel import workbook


class ReadExcel:

    @staticmethod
    def getExcelData(rowIndex, colIndex):
        workbook = openpyxl.load_workbook(
            "C:\\Users\\lokar\\PycharmProjects\\Automation_Projects\\SwagLab_Automation_Project\\TestData\\"
            "sampleData.xlsx")
        sheet = workbook["SwagLab"]

        data = sheet.cell(rowIndex, colIndex).value
        return data
