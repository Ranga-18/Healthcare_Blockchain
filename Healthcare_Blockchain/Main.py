from flask import Flask, render_template, request, redirect, url_for, session,session
import json
from web3 import Web3, HTTPProvider
import hashlib
from hashlib import sha256
import os
from datetime import datetime, timedelta

import sqlite3
import smtplib 
from email.message import EmailMessage

import random
import MySQLdb


import sendmaila as mail
mydb = MySQLdb.connect(host='localhost',user='root',passwd='root',db='healthcareblockchain')
conn = mydb.cursor()
app = Flask(__name__)

app.secret_key = 'welcome'
global uname, details

def readDetails(contract_type):
    global details
    details = ""
    blockchain_address = 'http://127.0.0.1:9545' #Blokchain connection IP
    web3 = Web3(HTTPProvider(blockchain_address))
    web3.eth.defaultAccount = web3.eth.accounts[0]
    compiled_contract_path = 'CounterFeit.json' #counter feit contract code
    deployed_contract_address = '0x9886fDCBD05648968875A832753F78EC8c5fEcdB' #hash address to access counter feit contract
    with open(compiled_contract_path) as file:
        contract_json = json.load(file)  # load contract info as JSON
        contract_abi = contract_json['abi']  # fetch contract's abi - necessary to call its functions
    file.close()
    contract = web3.eth.contract(address=deployed_contract_address, abi=contract_abi) #now calling contract to access data
    if contract_type == 'adduser':
        details = contract.functions.getUserDetails().call()
    if contract_type == 'productdata':
        details = contract.functions.getProductDetails().call()
    if contract_type == 'productdatau':
        details = contract.functions.getProductDetailsu().call()
    if contract_type == 'timedata':
        details = contract.functions.gettime().call()
    if len(details) > 0:
        if 'empty' in details:
            details = details[5:len(details)]    
    print(details)    

def saveDataBlockChain(currentData, contract_type):
    global details
    global contract
    details = ""
    blockchain_address = 'http://127.0.0.1:9545'
    web3 = Web3(HTTPProvider(blockchain_address))
    web3.eth.defaultAccount = web3.eth.accounts[0]
    compiled_contract_path = 'CounterFeit.json' #Counter feit contract file
    deployed_contract_address = '0x9886fDCBD05648968875A832753F78EC8c5fEcdB' #contract address
    with open(compiled_contract_path) as file:
        contract_json = json.load(file)  # load contract info as JSON
        contract_abi = contract_json['abi']  # fetch contract's abi - necessary to call its functions
    file.close()
    contract = web3.eth.contract(address=deployed_contract_address, abi=contract_abi)
    readDetails(contract_type)
    if contract_type == 'adduser':
        details+=currentData
        msg = contract.functions.setUserDetails(details).transact()
        tx_receipt = web3.eth.waitForTransactionReceipt(msg)
    if contract_type == 'productdata':
        details+=currentData
        msg = contract.functions.setProductDetails(details).transact()
        tx_receipt = web3.eth.waitForTransactionReceipt(msg)
    if contract_type == 'productdatau':
        details+=currentData
        msg = contract.functions.setProductDetailsu(details).transact()
        tx_receipt = web3.eth.waitForTransactionReceipt(msg)
    if contract_type == 'timedata':
        details+=currentData
        msg = contract.functions.settime(details).transact()
        tx_receipt = web3.eth.waitForTransactionReceipt(msg)
def to_datetime(datestring):  
       
    return datetime.strptime(datestring, '%d-%b-%Y %H:%M:%S')
@app.route('/index', methods=['GET', 'POST'])
def index():
    return render_template('index.html', msg='')

@app.route('/Login', methods=['GET', 'POST'])
def Login():
   return render_template('Login.html', msg='')
@app.route('/adminpage', methods=['GET', 'POST'])
def adminpage():
   return render_template('adminlogin.html', msg='')
@app.route('/fileuploadpage',methods=['GET','POST'])
def fileuploadpage():
    return render_template("fileuploadpage.html")
@app.route('/userpage', methods=['GET', 'POST'])
def userpage():
   return render_template('userpage.html', msg='')
@app.route('/viewfilepage',methods=['GET','POST'])
def viewfilepage():
    return render_template("viewfilepage.html")
@app.route('/searchdocpage',methods=['GET','POST'])
def searchdocpage():
    return render_template("searchdocpage.html")
@app.route('/nsearchdocpage',methods=['GET','POST'])
def nsearchdocpage():
    return render_template("nsearchdocpage.html")
@app.route('/signuppage', methods=['GET', 'POST'])
def signuppage():
   return render_template('signuppage.html', msg='')
@app.route('/patientlogin',methods=['GET','POST'])
def patientlogin():
    return render_template('patloginpage.html')
@app.route('/emlogin',methods=['GET','POST'])
def emlogin():
    return render_template('emloginpage.html')
@app.route('/clogin',methods=['GET','POST'])
def clogin():
    return render_template("careloginpage.html")

@app.route('/viewemrecord',methods=['GET','POST'])
def viewemrecord():
    

    return render_template("askemkey.html")



@app.route('/downloadpage',methods=['GET','POST'])
def downloadpage():
    uname=session.get('uname')
    utype=session.get('utype')
    pname=""
    cmd="SELECT p_name,status FROM request WHERE user_name='"+str(uname)+"'"
    conn.execute(cmd)
    data=conn.fetchone()
    pname=str(data[0])
    if str(data[1]=="Yes"):
        status = "none"
        readDetails('timedata')
        arr = details.split("\n")
        status = "none"
        sdate=""
        cdate=""
        for i in range(len(arr)-1):
            array = arr[i].split("#")
            if array[0] == uname and array[3]==pname:
                sdate=array[1]
                cdate=array[2]
                break
        print("sdate==",sdate)
        print("cdate=",cdate)
        now = datetime.now()
        yesterday = to_datetime(str(sdate))
        tomorrow = to_datetime(str(cdate))
        print("yesterday==",yesterday)
        print("today=",now)
        print("tomorrow==",tomorrow)
        if yesterday < now < tomorrow:
            pid=session.get('pid')
            return render_template("asksecretkey.html",pid=pid)
        else:
            msg="Medical Record Already Closed"
            return render_template('DoctScreen.html',msg=msg)
        
        msg="Request Approved by "+pname
        return render_template('DoctScreen.html',msg=msg)
        
    else:
        msg="Request Not Approved by "+pname
        return render_template('DoctScreen.html',msg=msg)
@app.route('/emkeyverify',methods=['GET','POST'])
def emkeyverify():
    if request.method == 'POST':
        global details
        pid=request.form['pid']
        sk=request.form['sk']
        #utype=session.get('utype')
        readDetails('productdata')
        admindata=[]
        doctordata=[]
        pname=""
        arr = details.split("\n")
        for i in range(len(arr)-1):
            array = arr[i].split("#")
            print("array[29]=",array[29])
            print("array[31]=",array[31])
            if pid==array[0] and array[31]=="Admin" and array[29]==str(sk):
                print("Inside If==1")
                for j in range(len(array)-1):
                    admindata.append(array[j])
            else:
                print("Inside else==1")
                msg="Secret Key Not Match"
                return render_template("askemkey.html",msg=msg)
        details=""
        readDetails('productdatau')
        arr = details.split("\n")
        n=24
        for i in range(len(arr)-1):
            array = arr[i].split("#")
            
            
            
            if pid==array[0]:
                print("Inside If==1")
                for j in range(len(array)-1):
                    doctordata.append(array[j])
            else:
                print("Inside else==1")
                msg="Secret Key Not Match"
                return render_template("askemkey.html",msg=msg)
        
        table_data = [doctordata[i:i + n] for i in range(0, len(doctordata), n)]
        print("admindata==",admindata)
        print("table_data==",table_data)
        return render_template("emdisplay.html",admindata=admindata,table_data=table_data)

@app.route('/keyverify',methods=['GET','POST'])
def keyverify():
    if request.method == 'POST':
        global details
        pid=session.get('pid')
        sk=request.form['sk']
        utype=session.get('utype')
        readDetails('productdata')
        admindata=[]
        doctordata=[]
        pname=""
        arr = details.split("\n")
        for i in range(len(arr)-1):
            array = arr[i].split("#")
            print("array[29]=",array[29])
            print("array[31]=",array[31])
            if pid==array[0] and array[31]=="Admin" and array[29]==str(sk):
                print("Inside If==1")
                for j in range(len(array)-1):
                    admindata.append(array[j])
            else:
                print("Inside else==1")
                msg="Secret Key Not Match"
                return render_template("asksecretkey.html",msg=msg)
        details=""
        readDetails('productdatau')
        arr = details.split("\n")
        n=24
        for i in range(len(arr)-1):
            array = arr[i].split("#")
            
            
            
            if pid==array[0]:
                print("Inside If==1")
                for j in range(len(array)-1):
                    doctordata.append(array[j])
            else:
                print("Inside else==1")
                msg="Secret Key Not Match"
                return render_template("asksecretkey.html",msg=msg)
        
        table_data = [doctordata[i:i + n] for i in range(0, len(doctordata), n)]
        print("admindata==",admindata)
        print("table_data==",table_data)
        if utype=='Doctor':
            return render_template("display.html",admindata=admindata,table_data=table_data)
        if utype=='Researcher':
            return render_template("display1.html",table_data=table_data)
        if utype=='Nusre':
            return render_template("display2.html",admindata=admindata,table_data=table_data)




@app.route('/userreqpage',methods=['GET','POST'])
def userreqpage():
    uname=session.get('uname')
    cmd="SELECT * FROM request where p_name='"+str(uname)+"' and status !='Yes'"
    print(cmd)
    conn.execute(cmd)
    cursor=conn.fetchall()
    print("length",len(cursor))
    results=[]
    if len(cursor)>0:
       
        for row in cursor:
            print(row)
            results.append(row[0])
            results.append(row[1])
            results.append(row[2])
            results.append(row[3])
            results.append(row[4])
            
            print("length of row",len(row))
    return render_template('patreq.html',results=results)
@app.route('/settimepage',methods=['GET','POST'])
def settimepage():
    pname=session.get('username')
    utype=session.get('utype')
    userlist=[]
    readDetails('adduser')
    arr = details.split("\n")
    status = "none"
    for i in range(len(arr)-1):
        array = arr[i].split("#")
        if array[0] != pname and array[5] != utype:
            userlist.append(array[0])
        else:
            continue
           
    print("userlist===",userlist)
    return render_template('settime2.html',res=userlist,pname=pname)
@app.route('/settimepage2',methods=['GET','POST'])
def settimepage2():
    usern = request.args.get('usern')
    print("Seleted User==",usern)
    pname=session.get('uname')
    session['selecteduser'] = usern
    return render_template('settime2.html',res=usern,pname=pname)
@app.route('/Settimeaction',methods=['GET','POST'])
def Settimeaction():
    if request.method == 'POST':
        global details
        uname_list=request.form.getlist('uname')
        sdate=request.form['sdate']
        cdate=request.form['cdate']
        pname=session.get('uname')
        readDetails('timedata')
        arr = details.split("\n")
        for uname in uname_list:
            print("uname==",uname)
            print("sdate==",sdate)
            print("cdate==",cdate)
            print("pname==",pname)
            status = "none"
            for i in range(len(arr)-1):
                array = arr[i].split("#")
                if array[0] == uname and array[3]==pname:
                    status = uname+" Time Already set for this user"
                    break
            if status == "none":
                data = uname+"#"+sdate+"#"+cdate+"#"+pname+"\n"
                saveDataBlockChain(data,"timedata")
        pname=session.get('username')
        utype=session.get('utype')
        userlist=[]
        readDetails('adduser')
        arr = details.split("\n")
        status = "none"
        for i in range(len(arr)-1):
            array = arr[i].split("#")
            if array[0] != pname and array[5] != utype:
                userlist.append(array[0])
            else:
                continue
        print("userlist===",userlist)        
        context = "Set Time task completed User Details saved in Blockchain"
        return render_template('settime2.html', msg=context,res=userlist)
        


            
            

@app.route('/adminloginaction',methods=['GET','POST'])
def adminloginaction():
    username = request.form['uname']
    passw = request.form['pass']
    if username=='admin' and passw=='admin':
        status="Welcome ! "+str(username)
        return render_template('adminhome.html', msg=status)
    else:
        return render_template("adminlogin.html",msg="incorrect credenitals")
@app.route('/eloginaction',methods=['GET','POST'])
def eloginaction():
    username = request.form['uname']
    passw = request.form['pass']
    pid=set()
    es=""
    if username=='emergency' and passw=='emergency':
        status="Welcome ! "+str(username)
        readDetails('productdata')
        arr = details.split("\n")
       
        status = "none"
        for i in range(len(arr)-1):
            array = arr[i].split("#")
            es=array[0]
            pid.add(es)
    return render_template('emhome.html', msg=status,pid=pid)
        

@app.route('/erequest',methods=['GET','POST'])
def erequest():
    pid1=request.form['pid']
    session['pid']=str(pid1)
    pid=set()
    es=""
    email=request.form['email']
    cmd="INSERT INTO erequest(pid,eemail,status) Values('"+str(pid1)+"','"+str(email)+"','Requested')"
    print(cmd)
    print("Inserted Successfully")
    conn.execute(cmd)
    mydb.commit()
    msg="Request Sent to Caretaker"
    readDetails('productdata')
    arr = details.split("\n")
    status = "none"
    for i in range(len(arr)-1):
        array = arr[i].split("#")
        es=array[0]
        pid.add(es)
    return render_template('emhome.html',msg=msg,pid=pid)

@app.route('/cloginaction1',methods=['GET','POST'])
def cloginaction1():
    otp=request.form['otp']
    pid=session.get('pid1')
    otp1=session.get('otp')
    if otp==str(otp1):
        readDetails('productdata')
        arr = details.split("\n")
        uname=""
        status = "none"
        for i in range(len(arr)-1):
            array = arr[i].split("#")
            if array[0] == pid:
                session['logged_in'] = True
                uname=array[1]
                status = "Welcome Care Taker of  "+uname
                break
        if status != 'none':
            #session['uname']=uname
            cmd="SELECT * FROM erequest where pid='"+str(pid)+"' and status !='Yes'"
            print(cmd)
            conn.execute(cmd)
            cursor=conn.fetchall()
            print("length",len(cursor))
            results=[]
            if len(cursor)>0:
                for row in cursor:
                    print(row)
                    results.append(row[0])
                    results.append(row[1])
                    results.append(row[2])
                    
                           
            print("length of row",len(row))

            return render_template('carScreen.html', msg=status,results=results)
        else:
            status= 'Invalid OTP'
            return render_template('careloginpage.html', msg=status)
        
@app.route('/ploginaction1',methods=['GET','POST'])
def ploginaction1():
    
    otp=request.form['otp']
    pid=session.get('pid1')
    otp1=session.get('otp')
    print("otp entered==",otp)
    print("otp gen==",otp1)
    if otp==str(otp1):
        readDetails('productdata')
        arr = details.split("\n")
        uname=""
        status = "none"
        for i in range(len(arr)-1):
            array = arr[i].split("#")
            if array[0] == pid:
                session['logged_in'] = True
                uname=array[1]
                status = "Welcome "+uname
                break
        if status != 'none':
            session['uname']=uname
            return render_template('patScreen.html', msg=status)
        else:
            status= 'Invalid OTP'
            return render_template('patloginpage.html', msg=status)
    else:
            status= 'Invalid OTP'
            return render_template('patloginpage.html', msg=status)
        

@app.route('/cloginaction',methods=['GET','POST'])
def cloginaction():
    pid = request.form['pid']
    session['pid1']=pid
    email = request.form['uname']
    readDetails('productdata')
    arr = details.split("\n")
    status = "none"
    for i in range(len(arr)-1):
        array = arr[i].split("#")
        if array[0] == pid and email == array[16]:
            username="Caretaker of:"+str(array[1])
            status = "Welcome "+username
            break
    
    
    
    if status != 'none':
        msg = EmailMessage()
        otp1 = random.randint(1000,5000)
        session['otp']=otp1
        print(otp1)
        msg.set_content("Login OTP : "+str(otp1))
        msg['Subject'] = 'OTP'
        msg['From'] = "poisonousplants2024@gmail.com"
        msg['To'] = email
        s = smtplib.SMTP('smtp.gmail.com', 587)
        s.starttls()
        s.login("poisonousplants2024@gmail.com", "wtfghdcknihmbaog")
        s.send_message(msg)
        s.quit()
        return render_template('cotpScreen.html', msg=status)
    else:
        status= 'login failed'
        return render_template('careloginpage.html', msg=status)

@app.route('/ploginaction',methods=['GET','POST'])
def ploginaction():
    global username, access_user,opt1
    pid = request.form['pid']
    session['pid1']=pid
    email = request.form['uname']
    
    readDetails('productdata')
    arr = details.split("\n")
    status = "none"
    for i in range(len(arr)-1):
        array = arr[i].split("#")
        if array[0] == pid and email == array[7]:
            username=array[1]
            status = "Welcome "+username
            break
    
    
    
    if status != 'none':
        msg = EmailMessage()
        otp1 = random.randint(1000,5000)
        session['otp']=otp1
        print(otp1)
        msg.set_content("Login OTP : "+str(otp1))
        msg['Subject'] = 'OTP'
        msg['From'] = "poisonousplants2024@gmail.com"
        msg['To'] = email
        s = smtplib.SMTP('smtp.gmail.com', 587)
        s.starttls()
        s.login("poisonousplants2024@gmail.com", "wtfghdcknihmbaog")
        s.send_message(msg)
        s.quit()
        return render_template('otpScreen.html', msg=status)
    else:
        status= 'login failed'
        return render_template('patloginpage.html', msg=status)

@app.route('/loginaction',methods=['GET','POST'])
def loginaction():
    global username, access_user
    username = request.form['uname']
    passw = request.form['pass']
    utype=request.form['utype']
    readDetails('adduser')
    arr = details.split("\n")
    status = "none"
    for i in range(len(arr)-1):
        array = arr[i].split("#")
        if array[0] == username and passw == array[1] and array[5] == utype:
            status = "Welcome "+username
            access_user = utype
            break
    session['logged_in'] = True
    session['uname'] = username
    session['utype'] = utype
    if status != 'none':
        return render_template('DoctScreen.html', msg=status)
    else:
        status= 'login failed'
        return render_template('userpage.html', msg=status)
@app.route('/searchdocaction',methods=['GET','POST'])
def searchdocaction():
    global details
    if request.method=='POST':
        pid=request.form['pid']
        session['pid']=pid
        readDetails('productdata')
        
        pname=""
        arr = details.split("\n")
        for i in range(len(arr)-1):
            array = arr[i].split("#")
            print("array[0]=",array[0])
            
        for i in range(len(arr)-1):
            array = arr[i].split("#")
            print("array[0]=",array[0])
            if pid==array[0]:
                pname=array[1]
                break
        print("Patient Name==",pname)
        
        return render_template('sendreq.html',pname=pname)
@app.route('/csendresponse',methods=['GET','POST'])
def csendresponse():
    global details
    pid = request.args.get('pid')
    rid = request.args.get('rid')
    readDetails('productdata')
    arr = details.split("\n")
    skey=""
    for i in range(len(arr)-1):
        array = arr[i].split("#")
        print("array[0]=",array[0])
        if pid==array[0]:
            skey=array[29]
            break
    print("Secret Key==",skey)
    cmd="SELECT eemail FROM erequest WHERE id='"+str(rid)+"'"
    conn.execute(cmd)
    data=conn.fetchone()
    useremail=str(data[0])
    print("Useremail===",useremail)
    msg = EmailMessage()
    otp = "Your Request is accepeted By Care Taker Your Access Key is:"+str(skey)+" for the patient Id: "+ pid
    print(otp)
    msg.set_content(str(otp))
    msg['Subject'] = 'Access Approval'
    msg['From'] = "poisonousplants2024@gmail.com"
    msg['To'] = useremail
    s = smtplib.SMTP('smtp.gmail.com', 587)
    s.starttls()
    s.login("poisonousplants2024@gmail.com", "wtfghdcknihmbaog")
    s.send_message(msg)
    s.quit()

    cmd="UPDATE erequest set status='Yes' where id='"+str(rid)+"'"
    print(cmd)
    print("Inserted Successfully")
    conn.execute(cmd)
    mydb.commit()
    cmd="SELECT * FROM erequest where pid='"+str(pid)+"' and status !='Yes'"
    print(cmd)
    conn.execute(cmd)
    cursor=conn.fetchall()
    print("length",len(cursor))
    results=[]
    if len(cursor)>0:
        for row in cursor:
            print(row)
            results.append(row[0])
            results.append(row[1])
            results.append(row[2])
            print("length of row",len(row))
    status="Logged In"

    return render_template('carScreen.html', msg=status,results=results)

@app.route('/sendresponse',methods=['GET','POST'])
def sendresponse():
    global details
    pid = request.args.get('pid')
    rid = request.args.get('rid')
    readDetails('productdata')
    arr = details.split("\n")
    skey=""
    for i in range(len(arr)-1):
        array = arr[i].split("#")
        print("array[0]=",array[0])
        if pid==array[0]:
            skey=array[29]
            break
    print("Secret Key==",skey)
    cmd="SELECT email FROM request WHERE id='"+str(rid)+"'"
    conn.execute(cmd)
    data=conn.fetchone()
    useremail=str(data[0])
    print("Useremail===",useremail)
    msg = EmailMessage()
    otp = "Your Request is accepeted By Patient Your Access Key is:"+str(skey)+" for the patient Id: "+ pid
    print(otp)
    msg.set_content(str(otp))
    msg['Subject'] = 'Access Approval'
    msg['From'] = "poisonousplants2024@gmail.com"
    msg['To'] = useremail
    s = smtplib.SMTP('smtp.gmail.com', 587)
    s.starttls()
    s.login("poisonousplants2024@gmail.com", "wtfghdcknihmbaog")
    s.send_message(msg)
    s.quit()

    cmd="UPDATE request set status='Yes' where id='"+str(rid)+"'"
    print(cmd)
    print("Inserted Successfully")
    conn.execute(cmd)
    mydb.commit()
    uname=session.get('uname')
    cmd="SELECT * FROM request where p_name='"+str(uname)+"' and status !='Yes'"
    print(cmd)
    conn.execute(cmd)
    cursor=conn.fetchall()
    print("length",len(cursor))
    results=[]
    if len(cursor)>0:
       
        for row in cursor:
            print(row)
            results.append(row[0])
            results.append(row[1])
            results.append(row[2])
            results.append(row[3])
            results.append(row[4])
            
            print("length of row",len(row))
    return render_template('patreq.html',results=results)




@app.route('/sendreq',methods=['GET','POST'])
def sendreq():
    global details
    pname = request.args.get('usern')
    pid=session.get('pid')
    print("Seleted User==",pname)
    uname=session.get('uname')
    session['pname'] = pname
    readDetails('adduser')
    arr = details.split("\n")
    status = "none"
    email=""
    for i in range(len(arr)-1):
        array = arr[i].split("#")
        if array[0] == uname:
            email=array[3]
            break
    


    cmd="INSERT INTO request(pid,user_name,email,p_name,secret_key,status) Values('"+str(pid)+"','"+str(uname)+"','"+str(email)+"','"+str(pname)+"','00000','Requested')"
    print(cmd)
    print("Inserted Successfully")
    conn.execute(cmd)
    mydb.commit()
    msg="Request Sent to"+pname
    return render_template('searchdocpage.html',msg=msg)




        


@app.route('/searchaction',methods=['GET','POST'])
def searchaction():
    pname=""
    dob=""
    gen=""
    bg=""
    aadharnumber=""
    mono=""
    email=""
    fathername=""
    mothername=""
    marriage=""
    spousename=""
    qualification=""
    occupation=""
    diet=""
    addr=""
    taddr=""
    dor=""
    doa=""
    hname=""
    hidno=""
    dname=""
    didno=""
    btype=""
    ptype=""
    pc=""
    ccp=""
    ch=""
    currentdate=""
    res=[]
    if request.method=='POST':
        pid=request.form['pid']
        readDetails('productdata')
        arr = details.split("\n")
        for i in range(len(arr)-1):
            array = arr[i].split("#")
            print("array[0]=",array[0])
            if pid==array[0]:
                res.append(pid)
                pname=array[1]
                res.append(pname)
                dob=array[2]
                res.append(dob)
                gen=array[3]
                res.append(gen)
                bg=array[4]
                res.append(bg)
                aadharnumber=array[5]
                res.append(aadharnumber)
                mono=array[6]
                res.append(mono)
                email=array[7]
                res.append(email)
                fathername=array[8]
                res.append(fathername)
                mothername=array[9]
                res.append(mothername)
                marriage=array[10]
                res.append(marriage)
                spousename=array[11]
                res.append(spousename)
                qualification=array[12]
                res.append(qualification)
                occupation=array[13]
                res.append(occupation)
                diet=array[14]
                res.append(diet)
                addr=array[15]
                res.append(addr)
                taddr=array[16]
                res.append(taddr)
                dor=array[17]
                res.append(dor)
                doa=array[18]
                res.append(doa)
                hname=array[19]
                res.append(hname)
                hidno=array[20]
                res.append(hidno)
                dname=array[21]
                res.append(dname)
                didno=array[22]
                res.append(didno)
                btype=array[23]
                res.append(btype)
                ptype=array[24]
                res.append(ptype)
                pc=array[25]
                res.append(pc)
                ccp=array[26]
                res.append(ccp)
                ch=array[27]
                res.append(ch)
                currentDate=array[30]
                uploadedby=array[31]
                res.append(currentDate)
                print("Res==",res)
                break
            else:
                status = "No Records found"
                continue
        
        return render_template("viewadminrecord.html",res=res)

@app.route('/docUploadAction',methods=['GET','POST'])
def docUploadAction():
    if request.method=='POST':
        uname=session.get('uname')
        pid=session.get('pid')
        height=request.form['height']
        weight=request.form['weight']
        temperature=request.form['temperature']
        pulserate=request.form['pulserate']
        bloodpressure=request.form['bloodpressure']
        respiratoryrate=request.form['respiratoryrate']
        Built=request.form['Built']
        Gait=request.form['Gait']
        Eye=request.form['Eye']
        Nose=request.form['Nose']
        Lips=request.form['Lips']
        Others=request.form['Others']
        systemicexamination=request.form['systemicexamination']
        investigations=request.form['investigations']
        diagnosis=request.form['diagnosis']
        treatment=request.form['treatment']
        prescription=request.form['prescription']
        doa=request.form['doa']
        dod=request.form['dod']
        advice=request.form['advice']
        totexp=request.form['totexp']
        uploadedby=str(uname)
        print("Uploaded By==",uploadedby)
        currentDate=datetime.now()
        data = pid+"#"+height+"#"+weight+"#"+temperature+"#"+pulserate+"#"+bloodpressure+"#"+respiratoryrate+"#"+Built+"#"+Gait+"#"+Eye+"#"+Nose+"#"+Lips+"#"+Others+"#"+systemicexamination+"#"+investigations+"#"+diagnosis+"#"+treatment+"#"+prescription+"#"+doa+"#"+dod+"#"+advice+"#"+totexp+"#"+str(currentDate)+"#"+uploadedby+"\n"
        saveDataBlockChain(data,"productdatau")
        context = "Patient Details saved in Blockchain"
        return redirect(url_for('downloadpage'))
        



                


@app.route('/UploadAction',methods=['GET','POST'])
def UploadAction():
    global otp
    if request.method=='POST':
        pid=request.form['pid']
        pname=request.form['pname']
        dob=request.form['dob']
        gen=request.form['gen']
        bg=request.form['bg']
        aadharnumber=request.form['aadharnumber']
        mono=request.form['mono']
        email = request.form['email']
        fathername=request.form['fathername']
        mothername=request.form['mothername']
        marriage=request.form['marriage']
        spousename=request.form['spousename']
        qualification=request.form['qualification']
        occupation=request.form['occupation']
        diet=request.form['diet']
        addr=request.form['addr']
        taddr=request.form['taddr']
        dor=request.form['dor']
        doa=request.form['doa']
        hname=request.form['hname']
        hidno=request.form['hidno']
        dname=request.form['dname']
        dquali = request.form['dquali']
        didno=request.form['didno']
        btype=request.form['btype']
        ptype=request.form['ptype']
        pc=request.form['pc']
        ccp=request.form['ccp']
        ch=request.form['ch']
        uploadedby="Admin"
        currentDate=datetime.now()

        status = "none"
        readDetails('productdata')
        msg = EmailMessage()
        otp = random.randint(1000,5000)
        print(otp)
        msg.set_content("Patient Id is : "+str(pid)+"Your Data Access Key is:"+str(otp))
        msg['Subject'] = 'Patient Id'
        msg['From'] = "poisonousplants2024@gmail.com"
        msg['To'] = email
        s = smtplib.SMTP('smtp.gmail.com', 587)
        s.starttls()
        s.login("poisonousplants2024@gmail.com", "wtfghdcknihmbaog")
        s.send_message(msg)
        s.quit()
        arr = details.split("\n")
        status = "none"
        for i in range(len(arr)-1):
            array = arr[i].split("#")
            if array[0] == pid:
                status = pid+" Patient Details Already Exists"
                break
        if status == "none":
            data = pid+"#"+pname+"#"+dob+"#"+gen+"#"+bg+"#"+aadharnumber+"#"+mono+"#"+email+"#"+fathername+"#"+mothername+"#"+marriage+"#"+spousename+"#"+qualification+"#"+occupation+"#"+diet+"#"+addr+"#"+taddr+"#"+dor+"#"+doa+"#"+hname+"#"+hidno+"#"+dname+"#"+dquali+"#"+didno+"#"+btype+"#"+ptype+"#"+pc+"#"+ch+"#"+ccp+"#"+str(otp)+"#"+str(currentDate)+"#"+uploadedby+"\n"
            saveDataBlockChain(data,"productdata")
            context = "Patient Details saved in Blockchain"
            return render_template('fileuploadpage.html', msg=context)
        else:
            return render_template('fileuploadpage.html', msg=status)



        
@app.route('/SignupAction', methods=['GET', 'POST'])
def SignupAction():
    if request.method == 'POST':
        global details
        fname = request.form['first']
        lname = request.form['last']
        email = request.form['email']
        uname = request.form['uname']
        passw = request.form['pass']
        
        dob=request.form['dob']
        state=request.form['state']
        country=request.form['country']
        utype=request.form['utype']
        status = "none"
        readDetails('adduser')
        arr = details.split("\n")
        status = "none"
        for i in range(len(arr)-1):
            array = arr[i].split("#")
            if array[0] == uname:
                status = uname+" Username already exists"
                break
        if status == "none":
            data = uname+"#"+passw+"#"+state+"#"+email+"#"+dob+"#"+utype+"\n"
            saveDataBlockChain(data,"adduser")
            context = "User signup task completed User Details saved in Blockchain"
            return render_template('Signuppage.html', msg=context)
        else:
            return render_template('Signuppage.html', msg=status)

@app.route('/Logout')
def Logout():
    session.clear()
    return render_template('index.html', msg='')



if __name__ == '__main__':
    app.run()










