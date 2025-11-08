const validacion = (correo, contrasenia, setError) => {
    
    const emailRegex = /^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$/;
        const passwordRegex = /^(?=.*[A-Za-z])(?=.*\d)[A-Za-z\d@$!%*?&]{8,}$/;

        if (!emailRegex.test(correo)) {
            setError("Correo inválido");
            return;
        }

        if (!passwordRegex.test(contrasenia)) {
            setError("La contraseña debe tener al menos 8 caracteres, una letra y un número");
            return;
        }

        setError("");
        alert("Formulario válido");
    
    
}
 
export default validacion;