from datetime import datetime,timedelta
dat=input()
addd=int(input())
datf=datetime.strptime(dat,"%Y-%m-%d")
endd=datf+timedelta(days=addd)
print(endd.strftime("%Y-%m-%d"))
