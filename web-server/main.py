import store
from fastapi import FastAPI
from fastapi.responses import HTMLResponse # permite hacer renderizado en HTML 

app = FastAPI()

@app.get('/')
def get_list():
    return [1,2,3]

@app.get('/contact')
def get_list():
    return {'name': 'platzi'}

@app.get('/pag', response_class=HTMLResponse)
def get_list_html():
    return '''
        <h1> Hola soy una pagina</h1>
        <p>Soy un parrafo</p>
    '''

def run():
    store.get_categories()

if __name__ == '__main__':
    run()
