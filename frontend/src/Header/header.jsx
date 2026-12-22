function Header(props) {
    return (
        <header className="header">
            <h1>{props.title}</h1>
            {props.subtitle && <p>{props.subtitle}</p>}
        </header>
    );
}

export default Header;