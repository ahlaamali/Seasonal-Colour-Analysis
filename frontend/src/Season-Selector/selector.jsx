

function Selector({onSeasonClick}){
    const handleSeasonClick=(season)=>{
        console.log(season);
        onSeasonClick();
    };
    
    return (
        <div className="season-selector">
            <div className = "Winter">
                <img className="winterImg"src="src/Images/winter.png" alt ="Winter image"
                onClick={()=>handleSeasonClick("Winter")}/>


            </div>
             <div className = "Autumn">
                <img className="autumnImg"src="src/Images/autumn.png" alt ="Autumn image"
                onClick={()=>handleSeasonClick("Autumn")}/>
               
            </div>
             <div className = "Spring">
                <img className="springImg"src="src/Images/spring.png" alt ="Spring image"
                onClick={()=>handleSeasonClick("Spring")}/>
               
            </div>
             <div className = "Summer">
                <img className="summerImg"src="src/Images/summer.png" alt ="Summer image"
                onClick={()=>handleSeasonClick("Summer")}/>
            </div>

        </div>

    )
}

export default Selector