import React, { useState } from 'react';
import axios from 'axios';

function Upload() {
    const [file, setFile] = useState(null);
    const [data, setData] = useState(null);

    const handleFileChange = (e) => {
        setFile(e.target.files[0]);
    };

    const handleUpload = async () => {
        const formData = new FormData();
        formData.append('file', file);

        try {
            const response = await axios.post('http://localhost:8000/api/upload/', formData, {
                headers: {
                    'Content-Type': 'multipart/form-data'
                }
            });
            setData(response.data);
        } catch (error) {
            console.error('Error uploading file', error);
        }
    };

    return (
        <div>
            <input type="file" onChange={handleFileChange} />
            <button onClick={handleUpload}>Upload</button>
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
