from flask import Flask,render_template,url_for,request,jsonify
from flask_sqlalchemy import SQLAlchemy
app=Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI']='sqlite:///bagisto.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS']=False
db=SQLAlchemy(app)

class Product(db.Model):
    id=db.Column(db.Integer,primary_key=True)
    name=db.Column(db.String(100),nullable=False)
    price=db.Column(db.Float,nullable=False)
    sdescription=db.Column(db.String(100),nullable=False)
    description=db.Column(db.Text,nullable=False)


@app.route('/')
def home():
    #data=Product.query.all()
    #data=Product.query.filter(Product.price<=15).all()
    #data=Product.query.order_by(Product.id.desc()).all()
    #data=Product.query.filter(Product.name.like("%M%")).all()
    data=Product.query.limit(4).all()
    return render_template("index.html", products=data)

@app.route('/about')
def aboutus():
    return render_template('about.html')

@app.route('/add_product',methods=['GET','POST'])
def add_product():
    if request.method=='POST':
        pname=request.form.get('name')
        price=request.form.get('price')
        sd=request.form.get('sdescription')
        des=request.form.get('description')
        new_product=Product(
            name=pname,
            price=float(price),
            sdescription=sd,
            description=des
        )
        db.session.add(new_product)
        db.session.commit()
        return redirect(url_for('home'))
        return "Product added successfully"
    return render_template("addproduct.html")

@app.route('/api/products',methods=['GET'])
def get_products():
    products=Product.query.all()
    return jsonify({products})

if __name__=="__main__":
    app.run(debug=True)


    
