import json, os, datetime
p='/opt/silievo/services/content/admin_console_state.json'
failed=['Reuters · AI', '机器之心', 'Pew Research Center', '中国信息通信研究院', 'Google 新闻 · OpenAI', 'The Guardian · AI', 'Google 新闻 · Anthropic Claude', 'Google 新闻 · Google Gemini', 'Axios', 'Google 新闻 · AI Agent', 'Google 新闻 · 人工智能大模型发布', 'SCMP · Tech', 'Google 新闻 · AI产品上线', 'Google 新闻 · 大模型开源', '雷锋网', 'Google 新闻 · AI智能体', 'Google 新闻 · Meta AI', 'Hugging Face Blog', 'Google Research Blog', 'Google 新闻 · AI芯片算力', 'Google 新闻 · 财联社AI']
d=json.load(open(p,encoding='utf-8'))
n=0
for s in d.get('sources',[]):
    if s.get('name') in failed and s.get('enabled',True):
        s['enabled']=False; n+=1
d['savedAt']=datetime.datetime.now(datetime.timezone.utc).replace(microsecond=0).isoformat().replace('+00:00','Z')
tmp=p+'.tmp'
json.dump(d,open(tmp,'w',encoding='utf-8'),ensure_ascii=False,indent=2); open(tmp,'a',encoding='utf-8').write('\n'); os.replace(tmp,p)
print('disabled_now',n,'enabled_total',sum(1 for s in d['sources'] if s.get('enabled',True)),'total',len(d['sources']))
