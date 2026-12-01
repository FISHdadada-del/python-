#B站视频爬取
#B站视频下载
def down_video(s):
    import os
    import requests
    import re
    from lxml import etree
    from moviepy import VideoFileClip
    url_movie = f'{s}'
    headers_movie = {
        'user-agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/156.0.0.0 Safari/537.36 Edg/156.0.0.0',
        'referer':'https://www.bilibili.com/',
        'cookie':"""buvid3=40ED9F7F-E571-7474-2E83-6209742D7BCB28093infoc; b_nut=1794021328; _uuid=710521FE10-922E-34AB-59E8-AF92FDD2326327977infoc; user_site=CN; buvid4=63E5AF70-CE26-F9C0-B8D9-C3CD6E2AE7C628583-026110711-6ZClngOGwAkzvzo9tOvDVQ%3D%3D; buvid_fp=05c3fb565ce7888be8e5689bbb4c112b; SESSDATA=33faa6f7%2C1809575547%2C8eb75%2Ab2CjBC9Df3zx1qDkPGW9RI2hV4xiI1VVDfLQJ2PacO_IMFKNmEXdzUsPc1_mIOfkLixhYSVjdHY0RKTVFjc05DVnQxTk1aTzVacGd6TndTZXVlR3pjVG16MUNreUdHWUJJNTNDbnowTnhrRVB2aE5sZ2tZc0w1MDhKTGhrc1dfazhpTG1TenF0YnJnIIEC; bili_jct=71bd63d0ff155dd861a1e7805e1a5ef0; DedeUserID=1289749537; DedeUserID__ckMd5=2797a7dbda932f21; sid=7ghxnzfl; default_sites=%5B%22CN%22%2C%22OVERSEAS%22%5D; bili_ticket=eyJhbGciOiJIUzI1NiIsImtpZCI6InMwMyIsInR5cCI6IkpXVCJ9.eyJleHAiOjE3OTQyODMzNTAsImlhdCI6MTc5NDAyNDA5MCwicGx0IjotMX0.Ijliact3zyes1NoG7FIKz99OOi44nE1EYxwbtTd9gsI; bili_ticket_expires=1794283290; CURRENT_QUALITY=0; rpdid=|(J|)R~R||JR0J'u~mR|kRJR|; bsource=search_bing; bmg_af_switch=1; bmg_src_def_domain=i0.hdslb.com; bmg_af_sc={"none":{"on":1,"def":"i0.hdslb.com"},"sgp":{"on":1,"def":"i0-sgp.hdslb.com"}}; home_feed_column=4; browser_resolution=812-783; CURRENT_FNVAL=4048; b_lsid=13BD5D75_1A1B4F2C5BA"""
    }
    response = requests.get(url=url_movie, headers=headers_movie)
    #print(response.text)
    tree = etree.HTML(response.text)
    title_bt = tree.xpath('//h1[@class="video-title special-text-indent"]/text()')
    #print(title_bt)
    sp = r'"baseUrl":"(.+?)"'
    urls = re.findall(sp, response.text)
    #print(urls)
    shiping = urls[0]
    #print(shiping)
    yingping = urls[-1]
    #print(yingping)
    print('视频下载中.....')
    print('音频下载中.....')
    #========================视频爬取==============================
    responsemp4 = requests.get(url=shiping, headers=headers_movie)
    with open(f'{title_bt}.mp4','wb') as f:
        f.write(responsemp4.content)
    #=========================音频爬取===============================
    responsemp3 = requests.get(url=yingping, headers=headers_movie)
    with open(f'{title_bt}.mp3','wb') as f:
        f.write(responsemp3.content)
    #=========================视频与音频剪辑===============================
    vedio0 = VideoFileClip(f'{title_bt}.mp4')
    vedio0.write_videofile(f'{title_bt}【Z】.mp4', audio=f'{title_bt}.mp3')
    #=========================移除多余MP4与MP3文件===============================
    os.remove(f'{title_bt}.mp4')
    os.remove(f'{title_bt}.mp3')

