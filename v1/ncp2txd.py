#Coded by Equillun, 11/22/19

#Initializations
OUTPUTFOLDER = "ncp2txd output"
notNCP = [] #gathers dirs of skipped files
nope = [] #gathers dirs of skipped .*ncp files

def fileProcess(inDir,outDir): #determines if file has .txd and writes .txd to OUTPUTFOLDER if yes
	global name
	if inDir[-3:] == "ncp" or inDir[-3:] == "NCP":
		with open (inDir, "rb") as file:
			file.seek(4)
			location = int.from_bytes(file.read(4), 'big')
			if location == 402653184: #18000000 in decimal
				nope.append(inDir)
			else:
				if inDir[-4:] != "gncp": #sets location to little endian for .xncp and .sncp files
					file.seek(4)
					location = int.from_bytes(file.read(4), 'little')
				location += 12 #C in decimal
				file.seek(location)
				txd = file.read()
				if name != "**":
					if not os.path.exists(outDir):
						os.makedirs(outDir)
					outDir = outDir + "\\" + name + ".txd"
				with open (outDir, "wb") as output:
					output.write(txd)
	else:
		notNCP.append(inDir)

def pause():
	print('Press any key to exit.')
	os.system("pause >nul")

import os, sys
try:
	K = sys.argv[1] #K = argument 1 in cmd line = input directory
except IndexError:
	K = input('File or folder path: ')

if os.path.isfile(K) == True: #single file processing
	name = "**"
	outDir = os.path.join(K + ".txd")
	fileProcess(K,outDir)
	if len(nope)>0:
		print('\nThis file (presumably) does not have a .txd file embedded.')
		pause()
	if len(notNCP)>0:
		print('\nThis file is not a .*ncp file.')
		pause()

else: #multi file processing
	#a lot of mess here but all it is is creating nonexistent file paths, error handling, and setting up inDir outDir
	if os.path.exists(K):
		if not os.path.exists(os.path.join(K, OUTPUTFOLDER)):
			os.makedirs(os.path.join(K, OUTPUTFOLDER))
		for root, folders, files in os.walk(K):
			for name in files:
				inDir = os.path.join(root, name)
				if len(root) > len(K):
					folder = root[len(K)+1:]
					if folder[0:(len(OUTPUTFOLDER))] != OUTPUTFOLDER:
						outDir = os.path.join(K, OUTPUTFOLDER, folder)
						fileProcess(inDir,outDir)
				else:
					outDir = os.path.join(K, OUTPUTFOLDER)
					fileProcess(inDir,outDir)
		outDir = os.path.join(K, OUTPUTFOLDER, "UnusedFiles.txt")
		with open (outDir, "w") as unused:
			text = '-----.*ncp files that (presumably) do not have a .txd file embedded: \n' + '\n'.join(nope) + '\n\n-----Other skipped files: \n' + '\n'.join(notNCP)
			unused.write(text)
	else:
		print('\n"',K,'" path does not exist.',sep='')
		pause()