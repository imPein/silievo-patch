import urllib.request, concurrent.futures as cf, re
C=[
("huxiu","https://www.huxiu.com/rss/0.xml"),
("woshipm","https://www.woshipm.com/feed"),
("dgtle","https://www.dgtle.com/rss/dgtle.xml"),
("expreview","https://www.expreview.com/rss.php"),
("ruancan","https://www.ruancan.com/feed"),
("appinn","https://www.appinn.com/feed/"),
("sina_tech","https://rss.sina.com.cn/tech/rollnews.xml"),
("people_it","http://www.people.com.cn/rss/it.xml"),
("people_scitech","http://www.people.com.cn/rss/scitech.xml"),
("leikeji","https://www.leikeji.com/rss"),
("wechat_jiqizhixin","https://decemberpei.cyou/rssbox/wechat-jiqizhixin.xml"),
("wechat_xinzhiyuan","https://decemberpei.cyou/rssbox/wechat-xinzhiyuan.xml"),
("wechat_aiqianxian","https://decemberpei.cyou/rssbox/wechat-aiqianxian.xml"),
("wechat_jikegongyuan","https://decemberpei.cyou/rssbox/wechat-jikegongyuan.xml"),
("wechat_shenkeji","https://decemberpei.cyou/rssbox/wechat-shenkeji.xml"),
("wechat_sanliukepro","https://decemberpei.cyou/rssbox/wechat-sanliukepro.xml"),
("infoq_all","https://www.infoq.cn/feed"),
]
UA="Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126 Safari/537.36"
def one(item):
    name,url=item
    try:
        req=urllib.request.Request(url,headers={"User-Agent":UA,"Accept":"application/rss+xml, application/atom+xml, application/xml, text/xml, */*"})
        with urllib.request.urlopen(req,timeout=15) as r:
            data=r.read(); n=len(re.findall(rb"<(?:item|entry)[ >]",data))
            return f"{name} ok {r.status} bytes={len(data)} items={n}"
    except Exception as e:
        return f"{name} ERR {type(e).__name__}: {str(e)[:80]}"
with cf.ThreadPoolExecutor(max_workers=8) as ex:
    for out in ex.map(one,C): print(out)
