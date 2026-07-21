import api from "../api/api";

export async function obtenerClientes(){
    /*const response = await fetch("http://localhost:8000/clientes");
    return response.json();*/

    const response = await api.get("/clientes");
    return response.data;
}

export async function crearCliente(cliente){

    const response = await api.post("/clientes", cliente);
    return response.data;
}