import './App.css';
import './Header/header.css';
import Header from './Header/header';
import Selector from './Season-Selector/selector';
import './Season-Selector/selector.css';
import Footer from './Footer/footer';

import './Footer/footer.css';
import Upload from './Upload-Page/upload-page';
import { useState } from 'react';



function App() {
  
  const [display, setDisplay] = useState(false);
  const [subSeason, setSubSeason] = useState('');
  const [season, setSeason] = useState('');

  async function getSeason() {
  const response = await fetch(
    'http://127.0.0.1:8000/season'
  );

  const data = await response.json();

  setSeason(data.season);
}

  return (
    <div className="landingPage">
        <Header title={display ? "Upload your photo" : "Choose your season"}/>

      <main className="seasonContent">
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
      <Footer />
    </div>
  );
}



export default App;
