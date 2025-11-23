import {Navigate} from 'react-router-dom'
import { useEffect, useState } from "react";
import api from "../api";
import { ACCESS_TOKEN, REFRESH_TOKEN } from "../constant";
import {jwtDecode} from "jwt-decode"


function ProtectedRoute({children,allowedRoles}){
    const [isAuthorized,setIsAuthorized] = useState(null)
     


   useEffect(()=>{
    auth();
   },[])  





   const refreshToken = async() =>{
    const refresh = localStorage.getItem(REFRESH_TOKEN);
    if (!refresh){
        setIsAuthorized(false);
        return
    }
    try{
        const res = await api.post("/token/refresh/",{refresh});
        if (res.status === 200){
            localStorage.setItem(ACCESS_TOKEN, res.data.access)
            setIsAuthorized(true)
        }else{
            setIsAuthorized(false)
        }
    }catch (error){
            console.log("Refresh failed:",error);
            setIsAuthorized(false)
            return;
            
       
    }
   }
   const auth = async() =>{
    const token = localStorage.getItem(ACCESS_TOKEN)
    if (!token){
        setIsAuthorized(false)
        return;

    }
    try{
        const decoded = jwtDecode(token)
        const tokenExpiration = decoded.exp;
        const now = Date.now()/1000
        if (tokenExpiration < now){
           const success =  await refreshToken();
           if (!success) return;
        }
        const userRole = decoded.role
        if (allowedRoles.includes(userRole)){
            setIsAuthorized(true)
        }else{
            setIsAuthorized(false)
        }

    }
    catch (error){
        console.log("Invalid Token",error);
        setIsAuthorized(false)
        
    }
    

   } ;
   if (isAuthorized === null) return <div> Loading .....</div>
   return isAuthorized ? children : <Navigate to = "/login"/>
    


}
export default ProtectedRoute;