from flask import Flask,render_template,request
import pandas as pd
import joblib


saved = joblib.load('delivery_model.joblib')
model = saved['model']
scaler = saved['scaler']
num = saved['num']
binary  = saved['binary']

app = Flask(__name__)

@app.route('/', methods = ['GET', 'POST'])
def home():
    time = None
    if request.method == 'POST':
        f = request.form

        del_info = pd.DataFrame([{
            'distance_km':float(f['distance_km']),
            'items':int(f['items']),
            'rain':int(f['rain'])
        }
        ])

    
        def glue(num_part,x_part):
            return pd.concat([
                pd.DataFrame(num_part,columns=num),
                x_part[binary]],axis=1)

        num_part = scaler.transform(del_info[num])
            
        del_time = glue(num_part,del_info)

        time = int(round(float(model.predict(del_time)[0])))
    
    return render_template('index.html', time=time)

if __name__=='__main__':
    app.run(debug=True)