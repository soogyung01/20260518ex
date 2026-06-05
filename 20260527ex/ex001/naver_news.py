import urllib.parse  # URL 문자열을 분석(parse) 하거나 인코딩 할 때 사용합니다.
import urllib.request  # 인터넷에 실제로 요청(request) 을 보내는 역할입니다.
import datetime
import json

client_id = 'gAnUEoa5e3xqvjV1LA2o'
client_secret = 'y0Mfk5kYTG'

#naver에서 데이터 가져오는 녀석
def getRequestUrl(url):
    req = urllib.request.Request(url)
    req.add_header('X-Naver-Client-Id', client_id)
    req.add_header('X-Naver-Client-Secret', client_secret)

    try:
        response = urllib.request.urlopen(req)
        if response.getcode() == 200:
            print(f'[{datetime.datetime.now()}]URL REQUEST SUCCESS!!')
            # print(f'response data: {response.read().decode('utf-8')}')  #.decode('utf-8')->문자열로 변환
        return response.read().decode('utf-8')
    except Exception as e:
        print(f'[{datetime.datetime.now()}] Error: {e}')

#naver에서 데이터 검색 하는 녀석
def getNaverSearch(node, srcText, start, display):
    base = 'https://openapi.naver.com/v1/search'
    node = f'/{node}.json'  # news.json
    parameters = f'?query={urllib.parse.quote(srcText)}&start={start}&display={display}'
    # https://openapi.naver.com/v1/search?query=날씨&start=1&display=100
    url = base + node + parameters
    # print(f'url: {url}')
    responseDecode = getRequestUrl(url)

    if responseDecode == None:
        return None
    else:
        return json.loads(responseDecode)

def getPostData(post, jsonResult, cnt):
    title = post['title']
    description = post['description']
    org_link = post['originallink']
    link = post['link']

    pDate = datetime.datetime.strptime(post['pubDate'],  '%a, %d %b %Y %H:%M:%S +0900')
    pDate = pDate.strftime('%Y-%m-%d %H:%M:%S')

    jsonResult.append({
        'cnt': cnt,
        'title': title,
        'description': description,
        'org_link': org_link,
        'link': link,
        'pDate': pDate
    })

def main():
    node = 'news'    # 크롤링 하는 대상
    srcText = input('검색어 입력: ')
    cnt = 0
    jsonResult = []   # json -> 데이터 교환 형식 {키:값} 형태로 

    jsonResponse = getNaverSearch(node, srcText, 1, 100)
    # print(f'jsonResponse: {jsonResponse}')
    # print(f'jsonResponse total: {jsonResponse['total']}')
    # print(f'jsonResponse items 0: {jsonResponse['items'][0]}')
    # print(f'jsonResponse items 0 title: {jsonResponse['items'][0]['title']}')
    # print(f'jsonResponse items 0 description: {jsonResponse['items'][0]['description']}')

    while jsonResponse != None and jsonResponse['display'] != 0:
        for post in jsonResponse['items']:
            cnt += 1
            getPostData(post, jsonResult, cnt)

        jsonResponse = getNaverSearch(node, srcText, jsonResponse['start'] + jsonResponse['display'], 100)
    # print(f'jsonResult: {jsonResult}')

    with open(f'{srcText}_naver_{node}.json', 'w', encoding='utf8') as f:
        jsonFile = json.dumps(jsonResult, indent=4, sort_keys=True,  ensure_ascii=False)
        f.write(jsonFile)

if __name__ == '__main__':
    main()