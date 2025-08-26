from fastapi import FastAPI
from fastapi.responses import JSONResponse
from fastapi.encoders import jsonable_encoder
from schemas.game_schema import GameSchema
from fastapi.middleware.cors import CORSMiddleware

server = FastAPI()


origins = ["http://localhost:5173"]

server.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)



games = [
    {
        'id' : 1,
        'name' : 'gta V',
        'year' : 2013
    },
    {
        'id' : 2,
        'name' : 'need for speed most wanted',
        'year' : 2005
    },
    {
        'id' : 3,
        'name' : 'God of war II',
        'year' : 2006
    }
]

@server.get('/', tags=['main'])
def main () :
    return JSONResponse(content={
        'msj' : 'server is running'
    })
    

@server.get('/games', tags=['games'])
def get_all_games () :
    
    return JSONResponse(content={
        'msj' : 'juegos obtenidos exitosamente',
        'data' : jsonable_encoder(games)
    }, status_code=200)
    
    
@server.post('/games', tags=['games'])
def create_game (data : GameSchema  ):
    
    games.append(jsonable_encoder(data))
    
    return JSONResponse(content={
        'msj' : 'game created',
        'data' : jsonable_encoder(games)
    }, status_code=201)
    

@server.put('/games/{id}', tags=['games'])
def update_game_by_id(id: int, data: dict):
    
    for juegoUpdate in games:
        
        print(juegoUpdate)
        
        if juegoUpdate['id'] == id:
            juegoUpdate['id']  = data['id']
            juegoUpdate['name'] = data['name']
            juegoUpdate['year'] = data['year']
        return JSONResponse(content={
            'msj' : "juego update exitosame",
            'data' : jsonable_encoder(games)
        })
            
            
            
@server.delete('/games/{id}', tags=['games'])
def delete_game_by_id (id:int):
    
    for deleteGame in games:
        
        if deleteGame['id'] == id:
            
            games.remove(deleteGame)
            
            return JSONResponse(content={
                'msj' : 'juego borrado',
                'data' : games
            })