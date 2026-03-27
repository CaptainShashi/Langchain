# import pipeline from transfromers
from transformers import pipeline
#define pipeline
model=pipeline('text-classification')
result=model('Am not happy with the output')
print(result)


# suppose if you want to use specific model
from transformers import pipeline
model=pipeline('text-classification',model='model_name')
result=model('input here')
print(result)






