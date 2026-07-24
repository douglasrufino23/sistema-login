const user_login = document.querySelector('#login-usuario');
const senha_login = document.querySelector('#login-senha');
const btn_login = document.querySelector('#btn-entrar');

btn_login.addEventListener('click', async (e) => {
    e.preventDefault();

    const user = user_login.value.trim();
    const senha = senha_login.value.trim();
    const dados_login = {
        usuario: user,
        senha: senha
    };

    try{
        const resposta = await fetch('http://127.0.0.1:5000/login', {
            method: 'POST',
            headers: {'Content-Type': 'application/json'},
            body: JSON.stringify(dados_login)
        });

        const mensagem = await resposta.json();

        if (resposta.ok) {
            alert(mensagem.sucesso);
        }

        else {
            alert(mensagem.sucesso)
        }
    }

    catch (erro) {
        alert('Erro ao acessar banco!');
    }

})

const btn_cadastrar = document.querySelector('#btn-link-cadastrar');
const box_cadastro = document.querySelector('#box-cadastro');
const box_login = document.querySelector('#box-login');
const cad_nome = document.querySelector('#cad-nome');
const cad_user = document.querySelector('#cad-usuario');
const cad_senha = document.querySelector('#cad-senha');
const btn_cadastro = document.querySelector('#btn-efetuar-cadastro');

btn_cadastrar.addEventListener('click', (e) => {
    e.preventDefault();
    box_login.classList.remove('ativo');
    box_cadastro.classList.add('ativo');
})

btn_cadastro.addEventListener('click', async () => {
    const dados = {
        nome: cad_nome.value,
        usuario: cad_user.value,
        senha: cad_senha.value
    }
    try {
        const resposta = await fetch('http://127.0.0.1:5000/cadastrar', {
            method: 'POST',
            headers: {'Content-Type': 'application/json'},
            body: JSON.stringify(dados)
        })

        const mensagem = await resposta.json();

        if (resposta.ok) {
            alert(mensagem.sucesso);

        }

        else {
            alert(mensagem.erro);
            
        }
    }
    catch (erro) {
        alert('Erro no banco.');
    }

})
