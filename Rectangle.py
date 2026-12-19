import os 
import re 
class MyRectangle:
    def __init__(self, foldername_by_user):
        self.foldername = foldername_by_user
    
    def get_txt_file_list(self):
        self.file_list=[]
        file_list = os.listdir(self.foldername)
        for file in file_list:
            if '.txt' in file:
                self.file_list.append(file)
    
    def read_files(self):
        self.perimeter_data=[]
        self.area_data=[]
        for file_name in self.file_list:
            file = open(file_name,'r')
            for line in file:
                numbers = re.findall(r'\d+', line)
                # calculation 
                if len(numbers) == 2:
                    area = int(numbers[0]) * int(numbers[1])
                    perimeter = 2*(int(numbers[0]) + int(numbers[1]))
                    # print(perimeter, area)
                    self.perimeter_data.append([file_name,numbers[0],numbers[1],perimeter])
                    self.area_data.append([file_name,numbers[0],numbers[1],area])

    def report_area(self):
        file = open("report_area.csv", 'w')
        file.write('filename,length,height,area\n')
        for line in self.area_data:
            file.write(str(line))
            file.write('\r\n')
        file.close()

    def report_perimeter(self):
        file = open("report_perimeter.csv", 'w')
        file.write("filename,length,height,perimeter\n")
        for line in self.perimeter_data:
            file.write(str(line))
            file.write('\r\n')
        file.close()
