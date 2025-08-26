import { useEffect, useState } from "react";
import { deleteG, getAll } from "./services/games.service";

export const App = () => {
  //aqui va la logica de programacion

  const [games, setGames] = useState();

  const handleGetGames = async () => {
    const data = await getAll();
    console.log(data.data);
    setGames(data.data)
    
  };

  const handleDeleteGame = async(id) => {
    await deleteG(id)
    
  }

  useEffect(() => {
    handleGetGames();


  }, []);

  


  //aca en el return se retorna html con la logica del codigo de arriba

  return (
    <>
      <div>
        <h1>games</h1>

        {
          games.map(item =>  (
            <div key={item?.id}>

              <p>{item?.name}</p>
              <p>{item?.year}</p>
              <button onClick={()=> {handleDeleteGame(item?.id)}}>delete</button>

            </div>
          ))
        }
      </div>
    </>
  );
};
