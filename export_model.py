import joblib
import delivery_model as dm

joblib.dump({
    'model':dm.model,
    'scaler':dm.scaler,
    'num':dm.num,
    'binary':dm.binary
}, 'delivery_model.joblib')

print('Saved -> delivery_model.joblib')