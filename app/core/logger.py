import logging,os,datetime
filename=datetime.datetime.now().strftime('%Y-%m-%d')+'.log'
logging.basicConfig(level=logging.INFO,handlers=[logging.FileHandler('logs/'+filename),logging.StreamHandler()])
logger = logging.getLogger(__name__)