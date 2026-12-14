import os
from datetime import datetime, timezone
from flask import Flask, render_template, jsonify, request, Response
app = Flask(__name__)
PASSWORD=os.getenv('MRB_APP_PASSWORD','')
TOKEN=os.getenv('TELEGRAM_BOT_TOKEN','')
CHAT=os.getenv('TELEGRAM_CHAT_ID','')
# Illustrative demo rows only; not live market data.
STOCKS=[
 {'symbol':'RELIANCE','name':'Reliance Industries','price':1284.5,'change':2.4,'volume_ratio':2.8,'turnover_cr':185.2,'vwap_gap':1.1,'rsi':64,'flow':78},
 {'symbol':'HDFCBANK','name':'HDFC Bank','price':972.3,'change':1.2,'volume_ratio':1.7,'turnover_cr':142.6,'vwap_gap':.6,'rsi':59,'flow':61},
 {'symbol':'TATAMOTORS','name':'Tata Motors','price':684.1,'change':-1.8,'volume_ratio':2.3,'turnover_cr':96.4,'vwap_gap':-1.2,'rsi':39,'flow':-67},
 {'symbol':'SBIN','name':'State Bank of India','price':812.6,'change':3.1,'volume_ratio':3.2,'turnover_cr':121.8,'vwap_gap':1.7,'rsi':68,'flow':86},
 {'symbol':'INFY','name':'Infosys','price':1542,'change':-.4,'volume_ratio':.9,'turnover_cr':78.3,'vwap_gap':-.2,'rsi':48,'flow':-12},
 {'symbol':'BEL','name':'Bharat Electronics','price':412.8,'change':2,'volume_ratio':2.5,'turnover_cr':88.1,'vwap_gap':.9,'rsi':63,'flow':72},
 {'symbol':'ITC','name':'ITC','price':438.7,'change':-1.1,'volume_ratio':1.9,'turnover_cr':55.2,'vwap_gap':-.8,'rsi':43,'flow':-49},
 {'symbol':'ICICIBANK','name':'ICICI Bank','price':1362.4,'change':1.6,'volume_ratio':2.1,'turnover_cr':110.7,'vwap_gap':.8,'rsi':61,'flow':69}]
@app.before_request
def auth():
 if request.path=='/health': return
 if PASSWORD and not (request.authorization and request.authorization.password==PASSWORD):
  return Response('Login required',401,{'WWW-Authenticate':'Basic realm="MrB Money Flow"'})
@app.get('/health')
def health(): return jsonify(status='ok',mode='DEMO',message='No live market feed connected')
@app.get('/')
def home(): return render_template('index.html')
@app.get('/api/stocks')
def stocks(): return jsonify(mode='DEMO',updated_at=datetime.now(timezone.utc).isoformat(),stocks=sorted(STOCKS,key=lambda x:x['flow'],reverse=True),note='Illustrative sample data only; not live prices or recommendations.')
@app.post('/api/telegram/test')
def telegram_test():
 if not TOKEN or not CHAT: return jsonify(ok=False,message='Telegram credentials are not configured.'),400
 try:
  import requests
  r=requests.post(f'https://api.telegram.org/bot{TOKEN}/sendMessage',json={'chat_id':CHAT,'text':'MrB Money Flow test alert. Connection test only; no live signal.'},timeout=15)
  ok=bool(r.json().get('ok')); return jsonify(ok=ok,message='Test alert sent.' if ok else 'Telegram rejected the test.'),(200 if ok else 400)
 except Exception: return jsonify(ok=False,message='Could not reach Telegram.'),502
if __name__=='__main__': app.run(host='0.0.0.0',port=int(os.getenv('PORT','8000')))
