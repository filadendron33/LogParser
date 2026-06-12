import tkinter as tk
from tkinter import filedialog
import os, sys, re, time, datetime, zipfile 
import pathlib as Path
import operator as op



def choosing_directory():
    root = tk.Tk()
    root.withdraw()

    file_path = filedialog.askdirectory()
    directory = Path.Path(file_path)
    
    return directory




def unzipping_files(directory):
    print("\tUnzipping files")


    print(directory)


    for (subdir, dirs, file) in os.walk(directory):
        if len(file) == 0:
            continue



        for zipFileName in file:
            if zipFileName.find(".zip") > 0:
                with zipfile.ZipFile(os.path.join(subdir, zipFileName)) as z:
                        for filename in z.namelist():
                            if filename.find("log_") > 0:
                                print("Unzipping %s" %zipFileName)
                                z.extract(filename, subdir)



def logFiles(directory):
    List = []
    print("Going through all logs")


    for(subdir, dirs, file) in os.walk(directory):
        if len(file) == 0:
            continue

        for name in file:
            if name.rfind(".log") < 0 or name.rfind(".zip") > 0 :
                continue
            List.append(os.path.join(subdir, name))


    return List


def outputLines(filelist, searchLine):

    linesForWriting = []

    for f in filelist:
        if "log_" in f or "EIB" in f:
            print ("Searching file " + f)
            with open(f) as file:
                AllLines = file.readlines()

            for line in AllLines:
                if searchLine in line:
                    linesForWriting.append(line)
        else:
            print("Wrong Log files")
            return

    if linesForWriting.__sizeof__() == 0:
        exit

    return linesForWriting


def createNewFile(lines, path):

    current_date = datetime.date.today()
    current_date = current_date.strftime("%d_%m_%y")

    newFileName = "MCLog_" + current_date + ".txt"

    newFile = path.joinpath(newFileName)


    f = open(newFile, 'w')

    for line in lines:
        f.write(line)


def MCLogs(filelist, path):
    print("Choose what type of lines you want to search:")
    print("1. User errors")
    print("2. State change")
    print("3. MES Events")
    print("4. LotChanged")
    print("5. Custom")
    mc_choice = int(input())

    writingLines = []

    

    
 

    match mc_choice:
        case 1:
            writingLines = outputLines(filelist, "USER_ERROR")
            createNewFile(writingLines, path)
            return
        case 2:
            writingLines = outputLines(filelist, "FireEvent_MachineStateChanged")
            createNewFile(writingLines, path)
            return
        case 3:
            writingLines = outputLines(filelist, "TTMES")
            createNewFile(writingLines, path)
            return
        case 4:
            writingLines = outputLines(filelist, "FireEvent_LotChanged")
            createNewFile(writingLines, path)
            return
        case 5:
            print("Insert word that you want to search:")
            searchLine = input()
            writingLines = outputLines(filelist, searchLine)
            createNewFile(writingLines, path)
            return
        case _:
            print("Wrong input")
            return


def PTOLogs():
    return

def main():
    

    file_list = []
    directory = choosing_directory()
    unzipping_files(directory)
    file_list = logFiles(directory)

    print("Searching Process logs or PTO Logs:")
    print("1. MC Logs")
    print("2. PTO Logs")
    print("Choose your type of logs:")
    log_choice = int(input())
    

    if log_choice == 1:
        for file in file_list:
            if "EIB" in file:
                print("Wrong log files")
        MCLogs(file_list, directory)
    elif log_choice == 2:
        PTOLogs()
    else:
        print("Wrong input")
        
        
    


        
    

main()
