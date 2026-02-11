import { useState } from "react";
import axios from "axios";

function Login({ onLogin }) {
  const [username, setUsername] = useState("");
  const [password, setPassword] = useState("");

  const handleSubmit = async (e) => {
    e.preventDefault();
    try {
      // 1. Get the Token from Django
      const res = await axios.post("http://127.0.0.1:8000/api/token/", {
        username,
        password,
      });
      // 2. Pass the token up to App.js
      onLogin(res.data.access);
    } catch (err) {
      alert("Invalid Credentials!");
    }
  };

  return (
    <div style={{ margin: "50px" }}>
      <h2>Login</h2>
      <form onSubmit={handleSubmit}>
        <input 
          placeholder="Username" 
          onChange={(e) => setUsername(e.target.value)} 
          style={{ padding: "8px", marginRight: "10px" }}
        />
        <input 
          type="password" 
          placeholder="Password" 
          onChange={(e) => setPassword(e.target.value)} 
          style={{ padding: "8px", marginRight: "10px" }}
        />
        <button type="submit" style={{ padding: "8px 16px" }}>Login</button>
      </form>
    </div>
  );
}

export default Login;