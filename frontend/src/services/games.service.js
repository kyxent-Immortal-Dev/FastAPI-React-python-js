import { httpClient } from "./http.service";

export const getAll = async () => {
  try {
    const response = await httpClient.get("/games");

    return await response.data;
  } catch (error) {
    throw new Error(error);
  }
};


export const deleteG = async(id) => {
    try {
        
        const response = await httpClient.delete(`/games/${id}`)

        return await response.data

    } catch (error) {
        throw new Error(error);
        
    }
}