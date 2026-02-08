import mysql.connector
import os
import time as t
p=input("Enter the Password of database:")
con=mysql.connector.connect(host='localhost',user='root',passwd=p)
c=con.cursor()
def Create_Database_Railway():
    try:
        s1="create database railway"
        c.execute(s1)
    except:
        s1="use railway"
        c.execute(s1)
Create_Database_Railway()
def connection():
    if con.is_connected():
        print("successfully connected")
connection()
def table_creation_railway():
    c=con.cursor()
    con.commit()
    try:
        s1="create table railway(name varchar(100),phno varchar(15) primary key,age int(4),gender varchar(50),from_f varchar(100),to_t varchar(100),date_d varchar(20),train_name varchar(100),train_no int,price int);"
        c.execute(s1)
    except:
        pass
table_creation_railway()
def table_creation_user_accounts():
    c=con.cursor()
    con.commit()
    try:
        s1="create table user_accounts(fname varchar(100),lname varchar(100),user_name varchar(100) primary key ,password varchar(100) , phno varchar(15),gender varchar(50),dob varchar(50),age varchar(4));"
        c.execute(s1)
    except:
        pass
table_creation_user_accounts()
def table_train():
    c=con.cursor()
    try:
        s="create table train(Train_name varchar(100),Train_no varchar(15) primary key,from_f varchar(100),to_t varchar(100),price varchar(10));"
        c.execute(s)
        s1="insert into train values('DURONTO EXPRESS',12265,'NEW DELHI','JAMMU',600)"
        c.execute(s1)
        s2="insert into train values('PRAYAGAJ EXPRESS',12418,'NEW DELHI','PRAYAGRAJ',450)"
        c.execute(s2)
        s3="insert into train values('PRAYAGAJ EXPRESS',12417,'PRAYAGRAJ','NEW DELHI',450)"
        c.execute(s3)
        s4="insert into train values('RAJDHANI EXPRESS',12425,'NEW DELHI','JAMMU',650)"
        c.execute(s4)
        s5="insert into train values('RAJDHANI EXPRESS',12426,'JAMMU','NEW DELHI',650)"
        c.execute(s5)
        s6="insert into train values('GARIB RATH EXPRESS',12910,'NEW DELHI','MUMBAI',500)"
        c.execute(s6)
        s7="insert into train values('GARIB RATH EXPRESS',12909,'MUMBAI','NEW DELHI',500)"
        c.execute(s7)
    except:
        pass
table_train()
def main():
    os.system('CLS')
    print('.'*38+'MY RAILWAY'+'.'*38)
    print('1.yes')
    print('2.no')
    c=int(input("do you want to continue or not:"))
    os.system('CLS') 
    while (c==1):
        os.system('CLS')
        print('.'*38+'MY RAILWAY'+'.'*38)
        print(' 1.TICKET BOOKING',"\n", '2.TICKET CHECKING',"\n",'3.TICKET CANCELLING',"\n",'4.ACCOUNT DETAILS',"\n",'5.LOG OUT')
        ch=int(input('enter your choice:'))
        if ch==1:
            ticket_booking()
        elif ch==2:
            ticket_checking()
        elif ch==3:
            ticket_cancelling()
        elif ch==4:
            acc_details()
        elif ch==5:
            print('THANK YOU')
            break
        else:
            print('WRONG INPUT')
            main()
def menu():
    print('.'*38+'MY RAILWAY'+'.'*38)
    print('1.YES')
    print('2.NO')
    ch=int(input('DO YOU WANT TO CONTINUE OR NOT:'))
    while ch==1:
        print('.'*38+'MY RAILWAY'+'.'*38)
        print('Are you a user or worker?\n1:User \n2:Worker')
        choice=int(input(' Enter your choice:'))
        if choice== 1:
                   print('1.SIGN IN')
                   print('2.SIGN UP')
                   print('3.DELETE ACCOUNT')
                   print('4.EXIT')
                   ch1=int(input('ENTER YOUR CHOICE:'))
                   if ch1==1:
                       a=checking()
                       if a==True:
                           print('WELCOME')
                           t.sleep(2)
                           main()
                       else:
                           continue
                   elif ch1==2:
                       a=checking_1()
                       if a==True:
                           t.sleep(2)
                           main()
                       else:
                           print('PASSWORD ALREADY EXISTS')
                           continue
                   elif ch1==3:
                       c=checking_2()
                       if c==True:
                           print('ACCOUNT DELETED')
                           continue 
                       else:
                           print('YOUR PASSWORD OR USER_NAME IS INCORRECT')
                           continue
                   elif ch1==4:
                       print('THANK YOU')
                       break
        elif choice==2:
            print('Welcome Worker')
            print('1.ADD TRAIN')
            print('2.DELETE TRAIN')
            print('3.EXIT')
            ch1=int(input('ENTER YOUR CHOICE:'))
            if ch1==1:
                addtrain()
                t.sleep(2)
                menu()
            elif ch1==2:
                remove_train()
                t.sleep(2)
                menu()
            elif ch1==3:
                print('THANK YOU')
                break
            else:
                print('PLEASE PUT CORRECT CHOICE')
                t.sleep(2)
                menu()
        
        else:
            print('PLEASE PUT CORRECT CHOICE')
            t.sleep(2)
            menu()
    if ch==2:
        print('Thanks for using')
    else:
        print('PLEASE PUT CORRECT CHOICE')
        t.sleep(2)
        menu()
def addtrain():
    tnm=input('enter train name:')
    tnm=tnm.upper()
    tno=input('enter train number:')
    fr=input('enter train starting point:')
    to=input('enter train destination:')
    a=input('Enter  ticket price:')
    fr=fr.upper()
    to=to.upper()
    data=(tnm,tno,fr,to,a)
    s1="insert into train values(%s,%s,%s,%s,%s)"
    c=con.cursor()
    c.execute(s1,data)
    con.commit()
    print('Train Added Successfully')
def remove_train():
    c=con.cursor()
    con.autocommit=True
    print('1.yes')
    print('2.no')
    ch=int(input ("do you want to continue or not:"))
    if ch==1:
        c.execute("select Train_name,Train_no from train")
        data=c.fetchall()
        d=list(data)
        print('TRAIN NAME \t \t Train No')
        for i in d:
            print(i[0],'\t',i[1])
        tno=input('enter Train number from the above list:')
        s1="delete from train where Train_no='"+tno+"'"
        c.execute(s1)
        print('TRAIN REMOVED')
    elif ch==2:
        print('THANK YOU')
    else:
        print('Put Valid Choice')
def ticket_booking():
    c=con.cursor()
    con.autocommit=True
    nm=input('enter your name:')
    phno=input('enter your phone number:')
    age=int(input('enter your age:'))
    print(' M=MALE','\n','F=FEMALE','\n','N=NOT TO MENTION')
    gender=input('enter your gender:')
    Gender=gender.upper()
    fr=input('enter your starting point:')
    to=input('enter your destination:')
    fr=fr.upper()
    to=to.upper()
    try:
        s2="select Train_name,Train_no ,price from train where from_f='"+fr+"' and to_t='"+to+"'"
        c.execute(s2)
        data=c.fetchall()
        d=list(data)
        print('TRAIN NAME \t \t Train No \t Price')
        for i in d:
            print(i[0],'\t',i[1],'\t'*2,i[2])
        tnm=input('Enter train name from above list as per your choice:')
        tno=int(input('Enter train no of the following train:'))
        price=int(input('Enter price of the following train:'))
        date1=input('enter date(dd):')
        date2=input('enter month(mm):')
        date3=input('enter year(yyyy):')
        date=date1+"/"+date2+"/"+date3
        a={'M':'MALE','F':'FEMALE','N':'NOT TO MENTION'}
        v=a[Gender]
        s=(nm,phno,age,v,fr,to,date,tnm.upper(),tno,price)
        s1="insert into railway values(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)"
        c.execute(s1,s)
        print('BOOKED SUCCESSFULLY')
    except:
        print('NO TRAINS AVAILABLE FOR YOUR DESTINATION')   
def ticket_checking():
    print('1.yes')
    print('2.no')
    ch=int(input("do you want to continue or not:"))
    if ch==1:
        phno=int(input('enter your phone number:'))
        try:
            s1="select * from railway where phno='"+phno+"'"
            c.execute(s1)
            data=c.fetchall()[0]
            Data=list(data)
            a=['NAME','PHONE NUMBER','AGE','GENDER','STARTING POINT','DESTINATION','DATE',]
            print(a[0],'::::',Data[0].upper())
            print(a[1],'::::',Data[1])
            print(a[2],'::::',Data[2])
            print(a[3],'::::',Data[3].upper())
            print(a[4],'::::',Data[4].upper())
            print(a[5],'::::',Data[5].upper())
            print(a[6],'::::',Data[6])  
        except:
            print('TICKET DOES NOT EXISTS')
    elif ch==2:
        print('THANK YOU')
    else:
        print('Put correct choices')
def ticket_cancelling():
    c=con.cursor()
    con.autocommit=True
    print('1.yes')
    print('2.no')
    ch=int(input ("do you want to continue or not:"))
    if ch==1:
        phno=input('enter your phone number:')
        s1="delete from railway where phno='"+phno+"'"
        c.execute(s1)
        print('TICKET CANCELLED')
    elif ch==2:
        print('THANK YOU')
    else:
        print('Put Valid Choice')
def checking_2():
    c=con.cursor()
    con.commit()
    a=input('USER NAME:')
    b=input('PASS WORD:')
    try:
        s1="select user_name from user_accounts where password='"+b+"'"
        c.execute(s1)
        data=c.fetchall()[0]
        data=list(data)
        if data[0]==a:
            print('IS THIS YOUR ACCOUNT?')
        s1="select user_name from user_accounts where password='"+b+"'"
        c1="select fname,lname from user_accounts where password='"+b+"'"
        c.execute(c1)
        data1=c.fetchall()[0]
        data1=list(data1)
        data1=data1[0]+' '+data1[1]
        c.execute(s1)
        data=c.fetchall()[0]
        data=list(data)
        if data[0]==a:
            x=['FIRST NAME','LAST NAME','PHONE NUMBER','GENDER','DATE OF BIRTH','AGE']
            s1="select fname,lname,phno,gender,dob,age from user_accounts where password='"+b+"'"
            c.execute(s1)
            data=c.fetchall()[0]
            data=list(data)
            print(x[0],':::',data[0])
            print(x[1],':::',data[1])
            print(x[2],':::',data[2])
            print(x[3],':::',data[3])
            print(x[4],':::',data[4])
            print(x[5],':::',data[5])
            print('1.yes')
            print('2.no')
            vi=int(input('enter your choice:'))
            if vi==1:
                b1="delete from user_accounts where password ='"+b+"'"
                c.execute(b1)
                return True
            elif vi==2:
                print('SORRY,RETRY')
    except:
        print('ACCOUNT DOES NOT EXIST')
        return False
def checking_1():
    c=con.cursor()
    con.commit()
    f=input("FIRST NAME:")
    l=input("LAST NAME:")
    n=f+" "+l
    a=input('USER NAME:')
    b=input('PASS WORD:')
    e=input('RE-ENTER YOUR PASSWORD:')
    ph=input("PHONE NUMBER:")
    print(' M=MALE','\n','F=FEMALE','\n','N=NOT TO MENTION')
    gen=input('ENTER YOUR GENDER:')
    print("ENTER YOUR DATE OF BIRTH")
    d=input("DD:")
    z=input("MM:")
    p=input("YYYY:")
    dob=d+'/'+z+'/'+p
    age=input('YOUR AGE:')
    v={'M':'MALE','F':'FEMALE','N':'NOT TO MENTION'}
    if b==e:
        data=(f,l,a,b,ph,v[gen],dob,age)
        c1="insert  into user_accounts values(%s,%s,%s,%s,%s,%s,%s,%s)"
        c.execute(c1,data)
        print('WELCOME',f,' ',l)
        return True 
    else:
        print('BOTH PASSWORDS ARE NOT MATCHING')
def checking():
    c=con.cursor()
    con.commit()
    a=input('USER NAME:')
    b=input('PASS WORD:')
    try:
        s1="select user_name from user_accounts where password='"+b+"'"   
        c1="select fname,lname from user_accounts where password='"+b+"'"
        c.execute(c1)
        data1=c.fetchall()[0]
        data1=list(data1)
        data1=data1[0]+' '+data1[1]
        c.execute(s1)
        data=c.fetchall()[0]
        data=list(data)[0]
        if data==a:
            print(' HII ',data1)
            return True
        else:
            print('Username or Password is incorrect')
    except:
        print('ACCOUNT DOES NOT EXIST')
        t.sleep(2)
def acc_details():
    a=input('USER NAME:')
    b=input('PASS WORD:')
    s="select fname,lname,phno,gender,dob,age from user_accounts where user_name='"+a+"'"
    c=con.cursor()
    c.execute(s)
    data=c.fetchall()
    for i in data:
        print('Name:',i[0]+' '+i[1],'\nPhone No:',i[2],'\nGender:',i[3],'\nDOB:',i[4],'\nAGE:',i[5])
menu()
