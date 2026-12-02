import requests
import json
import pymysql


Submint_name = 'SAMAJIANG'
api_url = 'https://mock.jsont.run/6zA7NH6ciqxNxGYzKO-Zx'

res = requests.get(api_url)
data = res.json()
movie_list =data.get('data', [])

def get_country_name(movie):
     cn = movie.get('制片地区')
     sc = movie.get('票房')
     return cn, sc

def get_score(movie):
    score = movie.get('评分')
    sc = movie.get('票房')
    return score, sc

if __name__ == '__main__':

    # 2. 初始化统计变量
    country_sum = dict()       # key:制片地区，value:累计票房
    score_30_35 = 0
    score_90_95 = 0
    score_none = 0
    for i in movie_list:
        area = i.get('制片地区')
        box = int(i.get('票房'))
        country_sum[area] = country_sum.get(area, 0) + box

        if i.get('评分') == '-' or i.get('评分') == '':
            score_none += box
        else :
            if float(i.get('评分'))>=3.0 and float(i.get('评分'))<3.5:
                score_30_35 += box
            elif float(i.get('评分'))>=9.0 and float(i.get('评分'))<9.5:
                score_90_95 += box





#根据票房排序
sorted_country_sum = sorted(country_sum.items(), key=lambda x: x[1], reverse=True)
qs = sorted_country_sum[:3]

#提交的数据表格
submit_data = [
    [Submint_name, qs[0][0], qs[0][1]],
    [Submint_name, qs[1][0], qs[1][1]],
    [Submint_name, qs[2][0], qs[2][1]],
    [Submint_name, '3.0-3.5',score_30_35],
    [Submint_name, '9.0-9.5',score_90_95],
    [Submint_name, '无评分',score_none]
]
print(submit_data)
conn = pymysql.connect(host='sh-cynosdbmysql-grp-1jr4abzk.sql.tencentcdb.com',port=29540, user='yingdao', password='9527', db='ydtest', charset='utf8')
cur = conn.cursor()
for i in submit_data:
    cur.execute('INSERT INTO result (`提交人`, `信息`, `票房总数`) VALUES (%s, %s, %s)', i)
conn.commit()
cur.close()
conn.close()

