file1 = open('Python/Codingal.txt','r')
file2 = open('Python/codingal updated.txt,'w')
for line if file1.readlines():
 if not (line.startswith('Coding')):
 print(line)
 file2.write(line)
 file2.close()
 file1.close()