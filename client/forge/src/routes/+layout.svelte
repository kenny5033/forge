<script lang="ts">
	import "$lib/app.css";
	import favicon from '$lib/assets/favicon.svg';
	import { faHamburger } from "@fortawesome/free-solid-svg-icons";
	import { FontAwesomeIcon } from "@fortawesome/svelte-fontawesome";

	let { children } = $props();
</script>

<svelte:head>
	<link rel="icon" href={favicon} />
	<link href="https://fonts.googleapis.com/css2?family=Roboto:ital,wght@0,100..900;1,100..900&display=swap" rel="stylesheet">
</svelte:head>

<header>
	<div>
		<h1>FORGE</h1>
		<h2>Workout app</h2>
	</div>
	<nav>
		<ul>
			<FontAwesomeIcon icon={faHamburger} />
		</ul>
	</nav>
</header>

<main>
{@render children()}
</main>

<style>
:global(body) {
	font-family: "Roboto", sans-serif;
}

header {
	display: flex;
	align-items: center;
	gap: 2em;

	div {
		display: flex;
		flex-direction: column;

		h1 {
			color: var(--forge-orange);
			margin: 0;
			font-size: 32pt;
		}

		h2 {
			margin: 0;
			font-size: 16pt;
		}
	}

	nav {
		justify-self: flex-end;
	}
}
</style>
