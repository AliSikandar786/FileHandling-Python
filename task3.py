import json 
fp1=open('users_data.json','r')
fp2=open('male.json','w')
fp3=open('female.json','w')
users_data=json.load(fp1)
users=users_data['users']

male_users=[]
female_users=[]

for user in users:
    if user['gender'] == "male":
        male_users.append(user)
    elif user['gender'] == "female":
        female_users.append(user)

json.dump(male_users,fp2)
json.dump(female_users,fp3)
print("New JSON Created")

fp1.close()
fp2.close()
fp3.close()
'''
read users_data.json file and 
write all male users in male.json file
and 
write all female users in female.json file.
'''