import winterImage from '../Images/winter.png';
import autumnImage from '../Images/autumn.png';
import springImage from '../Images/spring.png';
import summerImage from '../Images/summer.png';
import { useState } from 'react';


const seasons = [
    { name: "Winter", image: winterImage, sub: ["True Winter", "Cool Winter", "Bright Winter", "Deep Winter"] },
    { name: "Autumn", image: autumnImage, sub: ["Soft Autumn", "True Autumn", "Deep Autumn", "Warm Autumn"] },
    { name: "Spring", image: springImage, sub: ["Light Spring", "True Spring", "Bright Spring", "Warm Spring"] },
    { name: "Summer", image: summerImage, sub: ["Light Summer", "True Summer", "Soft Summer", "Deep Summer"] }
]


function Selector({onSeasonClick,onSubseasonClick}){
    const [open, setOpen] = useState(null);

    const pick = (sub) => {
        onSubseasonClick(sub);
        setOpen(null);
        console.log(sub);
    }
    
    return (
       
        <div className="season-selector">       
            {seasons.map(({ name, image, sub }) => (
                <div className={name} key={name}>
                    <img
                        className={`${name.toLowerCase()}Img`}
                        src={image}
                        alt={`${name} image`}
                        onClick={() => {
                            onSeasonClick(name);
                            setOpen(open === name ? null : name);
                        }}
                    />
                    {open === name && (
                        <div className="subseason-menu">
                            {sub.map((subseason) => (
                                <button key={subseason} onClick={() => pick(subseason)}>
                                    {subseason}
                                </button>
                            ))}
                        </div>
                    )}
                </div>
            ))}
        </div>
    )
}


export default Selector