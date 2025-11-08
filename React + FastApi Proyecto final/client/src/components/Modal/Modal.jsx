import style from "../Modal/Modal.module.css"

const Modal = ({children , setActiveModal}) => {

   
    return ( 
        <div className={style.Overlay}>
            <div className={style.contenedorModal}>
                <div className={style.encabezadoModal}>
                    <h3>{}</h3>
                    <button className={style.btnBorrar} onClick={()=>setActiveModal(false)} >X</button>
                   
                </div>
                {children}
            </div>
        </div>

    );
}   
 
export default Modal
