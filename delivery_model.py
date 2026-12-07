import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error,r2_score


delivery = pd.read_csv('delivery.csv')

X = delivery.drop(columns='delivery_minutes')
y = delivery['delivery_minutes']

X_train,X_test,y_train,y_test = train_test_split(X,y,test_size=.2,random_state=42)


num = ['distance_km','items']
binary = ['rain']

scaler = StandardScaler()
num_train = scaler.fit_transform(X_train[num])
num_test = scaler.transform(X_test[num])


def glue(num_part,x_part):
    return pd.concat([
        pd.DataFrame(num_part,columns=num),
        x_part[binary].reset_index(drop=True)],axis=1
        )

train = glue(num_train,X_train)
test = glue(num_test,X_test)    


model = LinearRegression().fit(train,y_train)

pred = model.predict(test)

print(f'Intercept : {round(model.intercept_,2)}')
print(f'MAE : {round(mean_absolute_error(y_test,pred),2)}')
print(f'R2_score : {round(r2_score(y_test,pred),2)}')

for name,weight in zip(train.columns,model.coef_):
    print(f'{name:24s} : {weight:8.2f}')


del_info = pd.DataFrame([
    {
        'distance_km':6,
        'items':2,
        'rain':1
    }
])

del_time = glue(scaler.transform(del_info[num]),del_info)

print(f'Delivery Time : {round(model.predict(del_time)[0])} minutes')