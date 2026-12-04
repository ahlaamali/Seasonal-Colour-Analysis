
import { useState, useEffect } from 'react';
import compressImage from './compress-image';

function ImageUpload({season,subSeason}) {
    const [photo, setPhoto] = useState(null);
    const [error, setError] = useState('');
    const [result, setResult] = useState(null);
    const [status, setStatus] = useState("idle");
    const [recommendations, setRecommendations] = useState(null);

    useEffect(() => {
    return () => {
        if (photo) {
            URL.revokeObjectURL(photo);
        }
    };
}, [photo]);


    async function handleUpload(file) {
        setStatus("loading");
        try {
        const compressedFile = await compressImage(file);  
        const formData = new FormData();
        
        formData.append('file', compressedFile);
        formData.append('season', season);
        formData.append('subSeason', subSeason);

      
            const response = await fetch('https://yajuvfg7k0.execute-api.ca-central-1.amazonaws.com/upload', {
            method: 'POST',
            body: formData,
            });

            if (!response.ok) {
                throw new Error('Please try again.');
            }

            const data = await response.json();
            console.log("Backend response:", data);
            setRecommendations(data.recommendations ?? null);

            setResult(data.result ?? data);
            setError('');
            setStatus("success"); 
            

        } catch (err) {
            console.error('Upload error:', err);
            setError(err.message || 'Upload failed. Please try again.');  
            setStatus("error");
          }
        
        }

    function handlePhotoChange(event) {
        const file = event.target.files[0];
        if (!file) return;
        if (!file.type.startsWith('image/')) {
            setError('Please choose an image file.');
            setStatus("error");
            return;
        }
      

        setPhoto(URL.createObjectURL(file));
        setResult(null);
        setRecommendations(null);
        setError('');
        handleUpload(file);
    }
    
    console.log("Selected season:", season);
    console.log("Result data:", result);

    return (
        <>
        <section className="image-upload">
            <div className="photo-container">
                {photo ? (
                    <img
                        src={photo}
                        alt="Your garment"
                        className="photo-preview"
                        
                    />
                ) : (
                    <p>Image</p>
                )}
            </div>

            <div className="upload-options">
                <label
                    htmlFor="choose-photo"
                    className="upload-button"
                >
                    Upload a photo
                </label>

                <input
                    id="choose-photo"
                    type="file"
                    accept="image/*"
                    onChange={handlePhotoChange}
                    className="file-input"
                />

      
           {error && <p role="alert">{error}</p>}
           {status === "loading" && (
            <p className="analyzing">
                Analyzing...
            </p>
         )}
           </div>

        {result && (
        <div className="analysis-fade-in">
            <h2>Your Colour Analysis</h2>

            {result.match >= 60 ? (
            <>
                <p>This colour works well with your {subSeason} palette!</p>

            </>
        ) : (
            <p>This colour doesn't work as well with your {subSeason} palette.</p>
        )}

        
        </div>
        )}
        
        </section>
        {result && result.match >= 60 &&
 recommendations?.recommendations?.length > 0 && (
    <section className="recommendations-section recommendations-fade-in">
        <div>

            <h2>Recommended Combinations</h2>

            <p className="recommendations-subtitle">
                Complementary colours that pair well with your seasonal palette.
            </p>

            <div className="recommendations-grid">

                {recommendations.recommendations.map((colour, index) => (
                    <div className="recommendation-card" key={index}>

                        <div
                            className="recommendation-swatch"
                            style={{ backgroundColor: colour.hex }}
                        />

                        <div className="recommendation-info">

                            <h3>{colour.name}</h3>

                            <p className="recommendation-reason">
                                {colour.reason}
                            </p>

                        </div>

                    </div>
                ))}

            </div>
        </div>
    </section>
        )}
    </>    
    );
}

export default ImageUpload;
