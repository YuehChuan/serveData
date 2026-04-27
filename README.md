pack images and trend (.csv) in to json, fastapi send 
saved into receive data folder using fastapi.

Test in python3.x

python -m venv venv

source activate venv/bin/activate

pip install fastapi uvicorn pillow requests pydantic
    
Usage

teminal1:    
uvicorn server:app --host 127.0.0.1 --port 9997 --reload   

terminal2:    
(venv)python send.py
