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
        <Header title={display ? "Upload your photo" : "Pick your season"}/>

      <main className="seasonContent">
          {display ? (
            <Upload
              onBack={() => setDisplay(false)}
              season={season}
            />
          ) : (
            <Selector
              onSeasonClick={(chosenSeason) => {
                setSeason(chosenSeason);
                setDisplay(true);
              }}
            />
          )}
  
      </main>
      <Footer />
    </div>
  );
}



/*
function App() {
  <title>Season Finder</title>
  return <Upload />;
}*/



export default App;
