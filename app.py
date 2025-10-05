from flask import Flask, render_template, request, redirect,url_for,session
from flask_mysqldb import MySQL
import MySQLdb.cursors
app = Flask(__name__)

app.config["MYSQL_HOST"] = "localhost"
app.config["MYSQL_USER"] = "root"
app.config["MYSQL_PASSWORD"] = "Kiki_0805"
app.config["MYSQL_DB"] = "std_info"
app.config["MYSQL_CURSORCLASS"] = "DictCursor"
mysql = MySQL(app)


#LOGIN
@app.route('/')
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        cur = mysql.connection.cursor()
        sql = "SELECT * FROM register WHERE username = %s AND password = %s" 
        cur.execute(sql,(username, password))
        res = cur.fetchone()
        cur.close()
        if res:
            session['username'] = res['username']
            return redirect(url_for('view'))
        else:
            return render_template("login.html", error="Go to Registration")
    return render_template("login.html")


#REGISTER
@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        email = request.form['email']

        cur = mysql.connection.cursor()
        sql = "SELECT * FROM register WHERE username = %s OR email = %s"
        cur.execute(sql, (username, email))
        res = cur.fetchone()
        cur.close()

        if res:
            return render_template("register.html", error="Username or Email already registered")

        cur = mysql.connection.cursor()
        sql = "INSERT INTO register (username, password, email) VALUES (%s, %s, %s)"
        cur.execute(sql, (username, password, email))
        mysql.connection.commit()
        cur.close()

        return redirect(url_for('login'))

    return render_template("register.html")



#VIEW
@app.route('/view')
def view():
    cur = mysql.connection.cursor()
    sql = "select*from std_marks"
    cur.execute(sql) 
    res = cur.fetchall() 
    return render_template("view.html",datas = res)


#ADD
@app.route('/add', methods=['GET','POST'])
def add():
    if request.method=='POST':
        name = request.form['name']
        reg_no = request.form['reg_no']
        tamil = int(request.form['tamil'])
        english = int(request.form['english'])
        maths = int(request.form['maths'])
        science = int(request.form['science'])
        social = int(request.form['social'])

        total = tamil + english + maths + science + social
        average = total / 5

        cur = mysql.connection.cursor()
        sql = "SELECT * FROM std_marks WHERE reg_no = %s"
        cur.execute(sql, (reg_no,))
        res = cur.fetchone()
        cur.close()

        if res:
            return render_template("index.html", error="Register number is already registered")


        cur = mysql.connection.cursor()
        sql = "insert into std_marks(name,reg_no,tamil,english,maths,science,social,total,average) values (%s,%s,%s,%s,%s,%s,%s,%s,%s)"
        cur.execute(sql,[name,reg_no,tamil,english,maths,science,social,total,average])
        mysql.connection.commit()
        cur.close()

        return redirect(url_for('view'))
    return render_template('index.html')


#UPDATE
@app.route('/edit/<string:id>', methods=['GET','POST'])
def edit(id):
    cur = mysql.connection.cursor()
    if request.method=='POST':
        name = request.form['name']
        reg_no = request.form['reg_no']
        tamil = int(request.form['tamil'])
        english = int(request.form['english'])
        maths = int(request.form['maths'])
        science = int(request.form['science'])
        social = int(request.form['social'])

        total = tamil + english + maths + science + social
        average = total / 5

   
        sql = "update std_marks set name=%s,reg_no=%s,tamil=%s,english=%s,maths=%s,science=%s,social=%s,total=%s,average=%s where id=%s"
        cur.execute(sql,[name,reg_no,tamil,english,maths,science,social,total,average,id])
        mysql.connection.commit()
        cur.close()
        return redirect(url_for('view'))
        cur = mysql.connection.cursor()
    sql = "select*from std_marks where id=%s"
    cur.execute(sql,[id])
    res=cur.fetchone()
    return render_template("edit.html",datas=res)


#SERACH
@app.route('/search', methods=['GET', 'POST'])
def search():
    datas = []

    
    reg = ""
    reg_search = ""
    marks = ""
    marks_condition = ""
    marks_search = ""

    if request.method == 'POST':
        reg = request.form.get('reg')
        reg_search = request.form.get('reg_search')
        marks = request.form.get('marks')
        marks_condition = request.form.get('marks_condition')
        marks_search = request.form.get('marks_search')

       
        query = "SELECT name, reg_no"

        
        if marks:
            query += f", {marks}"
        query += " FROM std_marks WHERE 1=1"

        values = []

        if reg and reg_search:
            if reg == 'equal_to':
                query += " AND reg_no = %s"
            elif reg == 'lesser_than':
                query += " AND reg_no < %s"
            elif reg == 'greater_than':
                query += " AND reg_no > %s"
            values.append(reg_search)

        if marks and marks_condition and marks_search:
            if marks_condition == 'equal_to':
                query += f" AND {marks} = %s"
            elif marks_condition == 'lesser_than':
                query += f" AND {marks} < %s"
            elif marks_condition == 'greater_than':
                query += f" AND {marks} > %s"
            values.append(marks_search)

        try:
            cur = mysql.connection.cursor(MySQLdb.cursors.DictCursor)
            cur.execute(query, values)
            datas = cur.fetchall()
            cur.close()
        except Exception as e:
            print("Database error:", e)

    return render_template(
        'search.html',datas=datas,selected_reg=reg,
        selected_reg_search=reg_search,
        selected_marks=marks,
        selected_marks_condition=marks_condition,
        selected_marks_search=marks_search)


    
    
#DELETE
@app.route('/delete/<string:id>', methods=['GET','POST'])
def delete(id):
    cur = mysql.connection.cursor()
    sql = "delete from std_marks where id=%s"
    cur.execute(sql,[id])
    mysql.connection.commit()
    cur.close()
    return redirect(url_for('view'))

@app.route('/delete_all')
def delete_all():
    cur = mysql.connection.cursor()
    sql = "delete from std_marks "
    cur.execute(sql)
    mysql.connection.commit()
    cur.close()
    return redirect(url_for('view'))  


#LOGOUT
@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))


# back
@app.route('/back')
def back():
    return redirect(url_for('view'))



if(__name__=='__main__'):
    app.secret_key='12345'
    app.run(debug=True)


