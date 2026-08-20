import pandas as pd
orders=pd.DataFrame(
    {
        'OrderID':[1,2,3],
        'Product':['Laptop','Phone','Monitor'],
        'City':['Almaty','Astana','Almaty']
    }
)
prices=pd.DataFrame({
    'City':['Almaty','Astana'],
    'ShippingFee':[1500,2500]
})
finaldf=pd.merge(orders,prices,on='City')
print(finaldf)
print(finaldf.to_csv('final_report.csv',index=False)) nu-blip