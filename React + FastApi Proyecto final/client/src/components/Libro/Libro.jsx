import style from "../Libro/Libro.module.css";
import Modal from "../Modal/Modal";
import { useState } from "react";

const Libro = ({nombre, descripcion, id, imagen}) => {

  const [ activeModal, setActiveModal ] = useState(false)

  const detalleModal = () => {
    setActiveModal(!activeModal)
  };
  
  return (

    activeModal? <Modal setActiveModal={setActiveModal} >
    <div className={style.ChildrenLibro}>
      <h1>{id}</h1>
      <h2>{nombre}</h2>
      <img src={imagen} alt="" />
      <p>{descripcion}</p>
    </div>
  </Modal>:

  <div className={style.containerLibro}>
      {/* <h1>{id}</h1> */}
      <img
        src={imagen}
        alt=""
      />
        {/* <p>{nombre}</p>
        <p>{descripcion}</p> */}
     
      <button className={style.botonVer} onClick={detalleModal}>
        {" "}
        Ver Libro
      </button>
    </div>
  );
};

export default Libro;
