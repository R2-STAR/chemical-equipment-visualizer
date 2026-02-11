import { useState } from "react";
import axios from "axios";

// we are extracting 'token' from the props here
function UploadCSV({ onSuccess, token }) {
  const [file, setFile] = useState(null);

  const handleUpload = async () => {
    if (!file) {
        alert("Please select a file first!");
        return;
    }

    const formData = new FormData();
    formData.append("file", file);

    try {
      // 2. We send the request WITH the token
      const res = await axios.post("http://127.0.0.1:8000/api/upload/", formData, {
        headers: {
          "Content-Type": "multipart/form-data",
          "Authorization": `Bearer ${token}` // <--- This was missing in your old file
        },
      });
      
      console.log("Upload success:", res.data);
      onSuccess(res.data); 
    } catch (err) {
      console.error("Full Error:", err);
      alert("Upload failed: " + (err.response?.data?.detail || "Check console for details"));
    }
  };

  return (
    <div style={{ margin: "20px 0", border: "1px solid #ddd", padding: "20px" }}>
      <h3>Upload Dataset</h3>
      <input type="file" onChange={(e) => setFile(e.target.files[0])} />
      <button onClick={handleUpload} style={{ marginLeft: "10px", padding: "5px 10px" }}>
        Upload
      </button>
    </div>
  );
}

export default UploadCSV;