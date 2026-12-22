import './App.css';
import './Header/header.css';
import Header from './Header/header';
import Selector from './Season-Selector/selector';
import './Season-Selector/selector.css';
import Footer from './Footer/footer';

import './Footer/footer.css';
import Upload from './Upload-Page/upload-page';
import { useState } from 'react';
import Steps from './Steps/Steps';


function App() {
  
  const [display, setDisplay] = useState(false);
  const [subSeason, setSubSeason] = useState('');
  const [season, setSeason] = useState('');

  return (
    <div className="landingPage">
        <Header title={display ? "Upload your photo" : "Seasonal Colour Analysis"}
        subtitle={!display ? "Choose your seasonal colour palette." : "Ensure the garment fills the entire photo."}/>

     <main className={`seasonContent ${display ? "uploadContent" : ""}`}>
          {display ? (
            <Upload
              onBack={() => setDisplay(false)}
              season={season}
              subSeason={subSeason}
          />
          ) : (
            <Selector
            onSeasonClick={(chosenSeason) => {
                  setSeason(chosenSeason);
              }}

            onSubseasonClick={(chosenSubseason) => {
                  setSubSeason(chosenSubseason);
                  setDisplay(true);
              }} 
          />
          )}
  
      </main>
      {!display && <Steps />}
      <Footer />
    </div>
  );
}



export default App;
