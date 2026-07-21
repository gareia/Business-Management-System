import { useState } from 'react'
import reactLogo from './assets/react.svg'
import viteLogo from './assets/vite.svg'
import heroImg from './assets/hero.png'
import './App.css'
import Clientes from "./pages/Clientes"

function App() {
  
  const [recargar, setRecargar] = useState(false);

  function actualizar() {

      setRecargar(!recargar);

  }

  return (
        <>

            <h1>Clientes</h1>
            <Clientes/>
        </>

    );

}

export default App
