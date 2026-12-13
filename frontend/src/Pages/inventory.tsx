import { Link } from "react-router-dom"


export function Inventory() {
    return(
        <>
            <nav>
				<ul>
					<li><Link to="/">Home</Link></li>
					<li><Link to="/Dashboard">Dashboard</Link></li>
                    <li><Link id="active" to="/Inventory">Inventory</Link></li>
					<li id="right"><a href="">Sign In</a></li>
					<li id="right"><a href="">Settings</a></li>
				</ul>
			</nav>
            <h1>This is the inventory page</h1>
        </>
    )
}