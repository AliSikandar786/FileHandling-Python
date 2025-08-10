#read abc.txt write data into new file i.e data.txt
fp1=open('abc.txt', 'r')
data=fp1.read()
fp2=open('data.txt', 'w')
fp2.write(data)
fp1.close()
fp2.close()