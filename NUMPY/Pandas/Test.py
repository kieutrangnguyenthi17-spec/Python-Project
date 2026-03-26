import pandas as pd
data={'a':-1.3,'b':11.7,'d':2.0,'f':10,'g':5}
ser=pd.Series(data, index=['a','b','c','d','f','g'])
print(ser['d'])
print(ser['c'])
print(ser[:'d'])