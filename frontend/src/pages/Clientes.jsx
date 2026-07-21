import {useState, useEffect} from "react";
import { obtenerClientes } from "../services/clienteService";

function Clientes(){
    const [clientes, setClientes] = useState([]);

    useEffect(()=>{
        obtenerClientes().then(data => setClientes(data));
    }, []);

    return (
        <div>

            <h2>Clientes</h2>

            {
                clientes.map(cliente => (
                    <p key={cliente.id}>
                        {cliente.nombre}
                    </p>
                ))
            }
        </div>
    )
}

export default Clientes;