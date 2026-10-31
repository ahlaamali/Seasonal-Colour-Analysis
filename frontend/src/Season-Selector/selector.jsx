import winterImage from '../Images/winter.png';
import autumnImage from '../Images/autumn.png';
import springImage from '../Images/spring.png';
import summerImage from '../Images/summer.png';


function Selector({onSeasonClick}){
    const handleSeasonClick=(season)=>{
        onSeasonClick(season);
    };
    
    return (
        <div className="season-selector">
                <div className = "Winter">
                    <img className="winterImg"src={winterImage} alt ="Winter image"
                onClick={()=>handleSeasonClick("Winter")}/>


            </div>
             <div className = "Autumn">
                <img className="autumnImg"src={autumnImage} alt ="Autumn image"
                onClick={()=>handleSeasonClick("Autumn")}/>
               
            </div>
             <div className = "Spring">
                <img className="springImg"src={springImage} alt ="Spring image"
                onClick={()=>handleSeasonClick("Spring")}/>
               
            </div>
             <div className = "Summer">
                <img className="summerImg"src={summerImage} alt ="Summer image"
                onClick={()=>handleSeasonClick("Summer")}/>
            </div>

        </div>

    )
}

export default Selector