import {Navigate, Route,Routes} from 'react-router-dom'
import './App.css';
import ProtectedRoute from './component/ProtectedRoute';
import Admin from './pages/Admin';
import Customer from './pages/Customer';
import Login from './pages/Login';
import Manager from './pages/Manager';
import Register from './pages/Register';



function App() {
  return (
    <Routes>
      <Route path='/login' element={<Login/>}/>
      <Route path='/register' element={<Register/>}/>
      <Route path='/manager' element={<ProtectedRoute allowedRoles={['manager']}>
        <Manager/>
      </ProtectedRoute>}/>
      <Route path='/admin' element={<ProtectedRoute allowedRoles={['admin']}>
        <Admin/>
      </ProtectedRoute>}/>
      <Route path='/customer' element={<ProtectedRoute allowedRoles={['customer']}>
        <Customer/>
      </ProtectedRoute>}/>
      <Route path='/' element={<Navigate to="/login" />} />
    </Routes>
  );
}

export default App;
