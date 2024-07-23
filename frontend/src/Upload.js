import React, { useState } from 'react';
import axios from 'axios';
import ClipLoader from "react-spinners/ClipLoader"; 

function Upload() {
    const [file, setFile] = useState(null);
    const [data, setData] = useState(null);
    const [loading, setLoading] = useState(false); // Add loading state

    const handleFileChange = (e) => {
        setFile(e.target.files[0]);
    };

    const handleUpload = async () => {
        setLoading(true); // Set loading to true when upload starts
        const formData = new FormData();
        formData.append('file', file);
        try {
            const response = await axios.post('https://drf-mongo-ntlk.onrender.com/api/upload/', formData, {
                headers: {
                    'Content-Type': 'multipart/form-data'
                }
            });
            setData(response.data);
        } catch (error) {
            console.error('Error uploading file', error);
        } finally {
            setLoading(false); // Set loading to false when upload is done
        }
    };

    return (
        <div>
            <input type="file" onChange={handleFileChange} />
            <button onClick={handleUpload} disabled={loading}>Upload</button>
            {loading && (
                <div className="spinner">
                    <ClipLoader size={50} color={"#123abc"} loading={loading} />
                </div>
            )}
            {data && (
                <div>
                    <h3>Nouns</h3>
                    <ul>{data.nouns.map((noun, index) => <li key={index}>{noun}</li>)}</ul>
                    <h3>Verbs</h3>
                    <ul>{data.verbs.map((verb, index) => <li key={index}>{verb}</li>)}</ul>
                </div>
            )}
        </div>
    );
}

export default Upload;