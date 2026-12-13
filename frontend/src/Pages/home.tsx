import { Link } from "react-router-dom"

export function Home() {
    return(
        <div>
            <nav>
				<ul>
					<li><Link id="active" to="/">Home</Link></li>
					<li><Link to="/Dashboard">Dashboard</Link></li>
                    <li><Link to="/Inventory">Inventory</Link></li>
					<li id="right"><a href="">Sign In</a></li>
					<li id="right"><a href="">Settings</a></li>
				</ul>
			</nav>
            <h1>This is the home page</h1>
        </div>
    )
}