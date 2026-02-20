
import requests
from PIL import Image
import numpy as np
from io import BytesIO

def silver_probability(image_url):
    try:
        r=requests.get(image_url,timeout=10)
        img=Image.open(BytesIO(r.content)).convert("RGB").resize((200,200))
        arr=np.array(img)

        r,g,b=arr[:,:,0],arr[:,:,1],arr[:,:,2]

        grayness=np.mean(
            1-(abs(r-g)+abs(r-b)+abs(g-b))/255
        )

        saturation=np.std(arr,axis=2).mean()

        score=grayness*0.7+(1-saturation/128)*0.3

        return float(round(score,2))
    except:
        return 0.0
