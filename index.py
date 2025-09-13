import os
import requests
import time

url='https://i1.sndcdn.com/artworks-000349407444-0ssiex-t500x500.jpg'
nome_arquivo='vitor.jpg'
camino=os.path.join(os.path.expanduser('~'),'Desktop')
completo=os.path.join(camino,nome_arquivo)
buscar=requests.get(url)
if buscar.status_code==200:
    with open(completo,'wb') as file:
        file.write(buscar.content)
        time.sleep(5)
        print('ok deu certo')
    os.remove(completo)
    print('removido')
else:
    print('ok deu errado')
