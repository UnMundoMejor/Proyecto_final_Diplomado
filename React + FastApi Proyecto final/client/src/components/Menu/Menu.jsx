import { useEffect, useState } from "react";
import Libro from "../Libro/Libro.jsx";
import style from "../Menu/Menu.module.css";
import axios from "axios";

const Menu = () => {
    const [ libros, setLibros ] = useState([]); 


  const obtenerLibros = async () => {
    try {
      const response = await axios.get("http://127.0.0.1:8000/api/libros");
      setLibros(response.data)
    } catch (error) {
      console.error("Error en la solicitud:", error);
    }
  };


  console.log(libros)
  useEffect(() => {
    obtenerLibros();
  }, []);


  return (
    <div className={style.containerMenu}>
      <div className={style.containerBienvenida}>
        <h2>MENSAJE DE BIENVENIDA</h2>
        <button>Tus Libros</button>
      </div>
      <div className={style.containerLibros}>
        {
            libros.map((libro)=>{
                return <Libro nombre={libro.nombre} descripcion={libro.descripcion} id={libro.id} imagen={libro.portada}/>
            })
        }
        </div>
    </div>
  );
};

export default Menu;
