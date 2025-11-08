import style from "./login.module.css"
import { useState } from "react";
import validacion from "../../utils/validacion"



const Login = () => {
    const [ correo, setCorreo ] = useState("");
    const [ contrasenia, setContrasenia ] = useState("");
    const [error, setError] = useState("");


    const handlerSubmit = (e)=>{
        e.preventDefault();
        validacion(correo, contrasenia, setError);
    }

    return ( <div className={style.containerLogin}>

        <form onSubmit={handlerSubmit}>
            <input type="text" name="correo" placeholder="correo" onChange={(e)=>{ setCorreo(e.target.value) }}/>
            <input type="password" name="contraseña" placeholder="contraseña" onChange={(e)=>{ setContrasenia(e.target.value) }} />
            <button>ingresar</button>
        </form>
        <p>{error}</p>

    </div> );
}
 
export default Login;